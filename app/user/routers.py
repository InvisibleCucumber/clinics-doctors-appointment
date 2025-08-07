from fastapi import APIRouter , HTTPException , Depends , status
from sqlalchemy.orm import Session
from app.database.db import get_db

from app.user import crud as crud_user
from app.user.schemas import UserLogin , UserSignUp , UserOut

from app.user.security import create_access_token , verify_password
#from app.user.deps import get_current_user

router = APIRouter()

@router.post("/" , response_model=UserOut , status_code=status.HTTP_201_CREATED)
def sign_up(data : UserSignUp , db : Session = Depends(get_db)):
    return crud_user.sign_up(db , data)

@router.post("/login")
def log_in(data : UserLogin , db : Session = Depends(get_db)):
    user = crud_user.get_user_by_username(db , data.username)
    if not user or not verify_password(data.password, user.password): # data.password --> Entry Pass / user.password --> Save in DB
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}
