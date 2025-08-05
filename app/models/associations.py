from sqlalchemy import Table , Column , Integer ,  ForeignKey
from app.database.db import Base

doctors_clinics = Table(
    "doctors_clinics" ,
    Base.metadata , 
    Column("doctor_id" , ForeignKey("doctors.id")) ,
    Column("clinic_id" , ForeignKey("clinics.id"))
)

doctors_patients = Table(
    "doctors_patients" ,
    Base.metadata , 
    Column("doctor_id" , ForeignKey("doctors.id")) ,
    Column("patient_id" , ForeignKey("patients.id"))
)

clinics_patients = Table(
    "clinics_patients" ,
    Base.metadata , 
    Column("clinic_id" , ForeignKey("clinics.id")) ,
    Column("patient_id" , ForeignKey("patients.id"))
)