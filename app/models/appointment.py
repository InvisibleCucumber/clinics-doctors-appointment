from sqlalchemy import String , Integer , ForeignKey , Column , DateTime
from app.database.db import Base
from sqlalchemy.orm import relationship

class Appointment(Base):
    __tablename__ = "apointments"

    id = Column(Integer , primary_key=True , index=True)
    name = Column(String , nullable=False , index=True)
    time = Column(DateTime , nullable=False)
    #status = Column()  # بعدا باید اضافه شود با Enum --> انجام شده - در حال رسیدگی - لغو شده

    # در فارن کی نیازی به ایمپورت کردن نیست فقط اسم جدولو توی رشته میاری
    doctor_id = Column(Integer , ForeignKey("doctors.id"))
    clinc_id = Column(Integer , ForeignKey("clinics.id"))
    patinet_id = Column(Integer , ForeignKey("patients.id"))

    # در ریلیشن شیپ  هم نیازی به ایمپورت ناریم فقط اسم رو به صورت رشته میاریم
    doctors = relationship("Doctor", back_populates="appointments")
    clinic = relationship("Clinic", back_populates="appointments")
    patient = relationship("Patient", back_populates="appointments")


# فارن کی و جداول میانی نوشته شود