from sqlalchemy import Integer , String , Column , ForeignKey
from app.database.db import Base
from sqlalchemy.orm import relationship
from app.models.associations import doctors_clinics , clinics_patients

class Clinic(Base):
    __tablename__ = "clinics"

    id = Column(Integer , primary_key=True , index=True)
    name = Column(String , nullable=False , index=True  , unique=True)
    address = Column(String , nullable=False , index=True)
    phone = Column(String , nullable=False , unique=True)
    user_id = Column(Integer , ForeignKey("users.id"))


    appointments = relationship("Appointment", back_populates="clinic")
    doctors = relationship("Doctor" , secondary=doctors_clinics , back_populates="clinics") # many to many
    patients = relationship("Patient" , secondary=clinics_patients , back_populates="clinics") # many to many

