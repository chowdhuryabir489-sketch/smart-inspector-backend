from config import bucket
import uuid

def upload_image_to_firebase(image_bytes: bytes, filename: str):
    # Generate unique name
    unique_name = f"inspections/{uuid.uuid4()}_{filename}"
    blob = bucket.blob(unique_name)
    blob.upload_from_string(image_bytes, content_type="image/jpeg")
    # Make file public (for testing). In production, you may want to use signed URLs.
    try:
        blob.make_public()
        return blob.public_url
    except Exception:
        # Fallback to gs:// path if public not allowed
        return f"gs://{bucket.name}/{unique_name}"
