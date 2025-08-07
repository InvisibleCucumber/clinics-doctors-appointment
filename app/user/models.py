from app.database.db import Base
from sqlalchemy import Column , Integer , String

class User(Base):
    id = Column(Integer , index=True , primary_key=True)
    name = Column(String , index=True , nullable=False)
    username = Column(Integer , nullable=False , unique=True)
    password = Column(String , nullable=False)
    