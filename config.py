import os
import firebase_admin
from firebase_admin import credentials, firestore, storage

# Initialize Firebase using service account JSON placed as 'firebase-key.json'
cred_path = os.path.join(os.path.dirname(__file__), "firebase-key.json")
if not os.path.exists(cred_path):
    # Warning: user must place their service account key at backend/firebase-key.json
    pass

cred = credentials.Certificate(cred_path)
# Replace YOUR_PROJECT_ID with your Firebase project id if you prefer, otherwise set in service account
firebase_admin.initialize_app(cred, {
    "storageBucket": os.getenv("FIREBASE_STORAGE_BUCKET", "<YOUR_PROJECT_ID>.appspot.com")
})

db = firestore.client()
bucket = storage.bucket()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    # Expect user to set OPENAI_API_KEY in environment or .env
    pass
