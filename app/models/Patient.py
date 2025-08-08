from sqlalchemy import String , Integer , ForeignKey , Column
from app.database.db import Base
from sqlalchemy.orm import relationship
from app.models.associations import doctors_patients , clinics_patients

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer , primary_key=True , index=True)
    name = Column(String , nullable=False , index=True)
    phone = Column(String , nullable=False , unique=True)
    age = Column(Integer , nullable=False)
    gender = Column(String , nullable=False , index=True)
    info = Column(String , nullable=True)
    user_id = Column(Integer , ForeignKey("users.id"))


    appointments = relationship("Appointment", back_populates="patient") # One to many
    doctors = relationship("Doctor" , secondary=doctors_patients , back_populates="patients") # many to many
    clinics = relationship("Clinic" , secondary=clinics_patients , back_populates="patients") # many to many

