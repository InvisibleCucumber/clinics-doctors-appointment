from pydantic import BaseModel

class DoctorBase(BaseModel):
    name : str

class DoctorCreate(DoctorBase):
   user_id : int

class DoctorOut(DoctorBase):
    id : int
   # user_id : int

    class Config:
        from_attributes = True
