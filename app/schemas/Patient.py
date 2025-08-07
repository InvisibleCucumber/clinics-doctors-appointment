from pydantic import BaseModel

class PatientBase(BaseModel):
    name : str
    phone : str
    age : int
    gender : str
    info : str | None = None

class PatientCreate(PatientBase):
    user_id : int

class PatientOut(PatientBase):
    id : int

    class Config :
        from_attributes = True
