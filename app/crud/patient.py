from app.models.patient import Patient
from app.schemas.patient import PatientCreate
from fastapi import HTTPException
from sqlalchemy.orm import Session

# Read
def get_patient_by_name(db : Session , name : str):
    return db.query(Patient).filter(Patient.name == name).first()

def get_patient_by_user_id(db : Session , user_id : int):
    return db.query(Patient).filter(Patient.user_id == user_id).first()

def get_all_patients(db : Session , skip : int = 0 , limit : int = 0):
    return db.query(Patient).offset(skip).limit(limit).all()

# Create
def create_patient(db : Session , data : PatientCreate):
    existing = get_patient_by_user_id(db , data.user_id)
    if existing :
        raise HTTPException(status_code=400 , detail="Patient already exist !")
    new_patient = Patient(**data.dict())
    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)
    return new_patient