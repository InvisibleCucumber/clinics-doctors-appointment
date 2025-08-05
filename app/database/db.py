from sqlalchemy.orm import DeclarativeBase , sessionmaker
from sqlalchemy import create_engine

class Base(DeclarativeBase):
    pass

URL = "sqlite:///./dbmodels.db"

engine = create_engine(URL , connect_args={"check_same _thread" : False})

SessionLocal = sessionmaker(bind=engine , autoflush=False , autocommit=False)


def get_db():
    db = SessionLocal()
    try :
        yield db
    finally :
        db.close()

