from pydantic import BaseModel
from sqlalchemy import DateTime

class AppointmentBase(BaseModel):
    name : str
    time : DateTime

class AppointmentCreate(AppointmentBase):
    id : int
    user_id : int
    doctor_id : int
    clinic_id : int
    patient_id : int

    class Config:
        from_attributes = True