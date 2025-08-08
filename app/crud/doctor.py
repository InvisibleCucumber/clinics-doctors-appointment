from app.schemas.doctor import DoctorCreate
from app.models.doctor import Doctor
from sqlalchemy.orm import Session
from fastapi import HTTPException

# Read
def get_doctor_by_name(db : Session , name : str):
    return db.query(Doctor).filter(Doctor.name == name).first()

def get_doctor_by_user_id(db : Session , user_id : int):
    return db.query(Doctor).filter(Doctor.user_id == user_id).first()

def get_all_doctors(db : Session , skip : int = 0 , limit : int = 100):
    return db.query(Doctor).offset(skip).limit(limit).all()

# Create
def create_doctor(db : Session , data : DoctorCreate):
    existing = get_doctor_by_user_id(db , data.user_id)
    if existing :
        raise HTTPException(status_code=400 , detail="Doctor already exists !")
    new_doctor = Doctor(**data.dict())
    db.add(new_doctor)
    db.commit()
    db.refresh(new_doctor)
    return new_doctor


# Update
# Delete