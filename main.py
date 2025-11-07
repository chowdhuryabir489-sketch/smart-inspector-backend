from fastapi import FastAPI, UploadFile, File, HTTPException, Depends
from models import InspectionResult
from service_firebase import save_report
from service_storage import upload_image_to_firebase
from service_auth import verify_firebase_token
from config import OPENAI_API_KEY, db
from openai import OpenAI
import base64, json, os
from dotenv import load_dotenv

load_dotenv()

if not OPENAI_API_KEY:
    # Try to read from environment after loading .env
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

if not OPENAI_API_KEY:
    raise RuntimeError('OPENAI_API_KEY is required. Set it in environment or backend/.env')

app = FastAPI(title="Safety Inspection AI API", version="4.0")
client = OpenAI(api_key=OPENAI_API_KEY)

@app.post("/inspect/", response_model=InspectionResult)
async def inspect_image(
    file: UploadFile = File(...),
    user=Depends(verify_firebase_token)
):
    try:
        user_id = user.get("uid")

        # Read file bytes
        image_bytes = await file.read()

        # Upload to Firebase Storage
        image_url = upload_image_to_firebase(image_bytes, file.filename)

        # Convert to base64 for AI analysis
        base64_image = base64.b64encode(image_bytes).decode("utf-8")

        # Prompt for structured JSON
        prompt_text = """You are an HSE expert. Analyze the image for safety hazards and return ONLY a JSON object with these fields:
{
  "hazard": "short description of the primary hazard",
  "risk_level": "Low / Medium / High",
  "recommendation": "clear corrective action to mitigate/eliminate the hazard"
}
Return valid JSON only."""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an expert HSE inspector."},
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt_text},
                        {"type": "image_url", "image_url": f"data:image/jpeg;base64,{base64_image}"}
                    ]
                }
            ],
            temperature=0.2
        )

        raw_output = response.choices[0].message.content.strip()

        try:
            result_json = json.loads(raw_output)
        except json.JSONDecodeError:
            raise HTTPException(status_code=500, detail=f"Invalid JSON from AI: {raw_output}")

        # Attach image URL and user id
        result_json["image_url"] = image_url
        result_json["user_id"] = user_id

        result = InspectionResult(**result_json)

        # Save to Firestore
        save_report(result.dict())

        return result

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/reports/")
def get_user_reports(user=Depends(verify_firebase_token)):
    user_id = user.get("uid")
    reports_ref = db.collection("safety_reports").where("user_id", "==", user_id).stream()
    reports = [r.to_dict() for r in reports_ref]
    return {"user_id": user_id, "reports": reports}
