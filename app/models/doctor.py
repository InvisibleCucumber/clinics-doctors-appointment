from sqlalchemy import String , Integer , ForeignKey , Column
from app.database.db import Base
from sqlalchemy.orm import relationship

from app.models.associations import doctors_clinics , doctors_patients
class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer , primary_key=True , index=True)
    name = Column(String , nullable=False , index=True)
    user_id = Column(Integer , ForeignKey("users.id"))

    appointments = relationship("Appointment", back_populates="doctor") # one to many
    clinics = relationship("Clinic" , secondary=doctors_clinics , back_populates="doctors") # many to many
    patients = relationship("Patient" , secondary=doctors_patients , back_populates="doctors") # many to many
