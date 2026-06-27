from pydantic import BaseModel
from datetime import date


class MSMECreate(BaseModel):
    business_name: str
    owner_name: str
    business_type: str
    gst_number: str
    pan_number: str
    registration_number: str
    phone: str
    email: str
    address: str
    city: str
    state: str
    registration_date: date


class MSMEResponse(MSMECreate):
    id: int

    class Config:
        from_attributes = True