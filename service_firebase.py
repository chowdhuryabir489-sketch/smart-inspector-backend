from config import db
from datetime import datetime

def save_report(data: dict):
    # Add timestamp
    data_to_save = dict(data)
    data_to_save['timestamp'] = datetime.utcnow().isoformat()
    doc_ref = db.collection("safety_reports").add(data_to_save)
    return str(doc_ref[1].id)
