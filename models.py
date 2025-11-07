from pydantic import BaseModel
from typing import Optional

class InspectionResult(BaseModel):
    hazard: str
    risk_level: str
    recommendation: str
    image_url: Optional[str] = None
    user_id: Optional[str] = None
