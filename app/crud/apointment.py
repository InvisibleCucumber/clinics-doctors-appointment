from app.models.appointment import Appointment
from app.schemas.appointment import AppointmentCreate
from sqlalchemy.orm import Session
from fastapi import HTTPException
from sqlalchemy import DateTime

# Read
def get_appointment_by_name(db : Session , name : str):
    return db.query(Appointment).filter(Appointment.name == name).first()

def get_appointment_by_user_id(db : Session , user_id : int):
    return db.query(Appointment).filter(Appointment.user_id == user_id).first()

def get_appointment_by_doctor_id(db : Session , doctor_id : int):
    return db.query(Appointment).filter(Appointment.doctor_id == doctor_id).first()

def get_appointment_by_clinic_id(db : Session , clinic_id : int):
    return db.query(Appointment).filter(Appointment.clinc_id == clinic_id).first()

def get_appointment_by_patient_id(db : Session , patient_id : int):
    return db.query(Appointment).filter(Appointment.patient_id == patient_id).first()

def get_appointment_by_time(db : Session , time : DateTime):
    return db.query(Appointment).filter(Appointment.time == time).first()

# Create
def create_appointment(db : Session , data : AppointmentCreate):
    #  بیمار در این تایم نوبت دیگری نداشته باشد
    patient_conflict = db.query(Appointment).filter(Appointment.patinet_id == data.patient_id , 
                                                    Appointment.time == data.time).first()
    if patient_conflict:
        raise HTTPException(status_code=400, detail="This patient already has an appointment at this time.")

    # دکتر در این تایم بیمار دیگری نداشته باشد
    doctor_conflict = db.query(Appointment).filter(Appointment.doctor_id == data.doctor_id , 
                                                    Appointment.time == data.time).first()
    if doctor_conflict:
        raise HTTPException(status_code=400, detail="This doctor already has an appointment at this time.")
    
    # دکتر در این تایم در کلینیک دیگری نباشد
    doctor_clinic_conflict = db.query(Appointment).filter(Appointment.doctor_id == data.doctor_id , 
                                                           Appointment.time == data.time ,
                                                           Appointment.clinc_id != data.clinic_id)
    if doctor_clinic_conflict:
        raise HTTPException(status_code=400, detail="This doctor is already assigned to another clinic at this time.")

    new_appointment = Appointment(**data.dict())
    db.add(new_appointment)
    db.commit()
    db.refresh(new_appointment)
    return new_appointment
