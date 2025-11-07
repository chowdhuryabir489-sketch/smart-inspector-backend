# Safety Inspection AI - Full Project (Flutter + FastAPI)

This package contains a ready-to-run backend and a minimal Flutter frontend for a Safety Inspection app.
The backend uses FastAPI, OpenAI Vision (via chat completions multimodal), and Firebase for storage and auth.

## Setup Summary

1. Place your Firebase service account JSON as `backend/firebase-key.json`.
2. Set `FIREBASE_STORAGE_BUCKET` env var or replace in `backend/config.py`.
3. Create a `.env` with `OPENAI_API_KEY=sk-...` or set the env var in your system.
4. Install backend deps:
   ```
   cd backend
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
5. Run backend:
   ```
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```
6. Open Flutter frontend:
   ```
   cd frontend
   flutter pub get
   flutter run
   ```

Notes:
- For Android emulator use backend URL http://10.0.2.2:8000/inspect/
- The OpenAI model call uses a multimodal chat completion pattern; you must have appropriate model access.
- This project is a starting point. Review security settings for production (do not leave storage public).
