from sqlalchemy.orm import Session
from app.models.clinic import Clinic
from app.schemas.clinic import ClinicCreate
from fastapi import HTTPException

#Read
def get_clinic_by_name(db : Session , name : str):
    return db.query(Clinic).filter(Clinic.name == name).first()

def get_clinic_by_user_id(db : Session , user_id : int):
    return db.query(Clinic).filter(Clinic.user_id == user_id).first()

def get_all_clinics(db : Session , skip : int = 0 , limit : int = 100):
    return db.query(Clinic).offset(skip).limit(limit).all()

# Create
def create_clinic(db : Session , data : ClinicCreate):
    existing = get_clinic_by_user_id(db , data.user_id)
    if existing :
        raise HTTPException(status_code=400 , detail="Clinic already exist !")
    new_clinic = Clinic(**data.dict())
    db.add(new_clinic)
    db.commit()
    db.refresh(new_clinic)
    return new_clinic

