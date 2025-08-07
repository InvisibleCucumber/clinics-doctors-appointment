from pydantic import BaseModel

class ClinicBase(BaseModel):
    name : str
    address : str
    phone : str

class ClinicCreate(ClinicBase):
    user_id : int

class ClinicOut(ClinicBase):
    id : int
   # user_id : int

    class Config:
        from_attributes = True
