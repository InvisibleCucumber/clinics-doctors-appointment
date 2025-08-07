from sqlalchemy.orm import Session
from app.user.models import User
from app.user.schemas import UserLogin , UserSignUp
from fastapi import HTTPException
from app.user.security import hash_password , verify_password

# Create
def sign_up(db : Session , data : UserSignUp):
    existing_user = db.query(User).filter(User.username == data.username).first()
    if existing_user :
        raise HTTPException(status_code=400 , detail="Username  already exists")
    new_user = User(name = data.name , username = data.username , password = hash_password(data.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# Read
def get_user_by_username(db : Session , username : str):
    return db.query(User).filter(User.username == username).first()

# Authenticate User
def authenticate_user(db : Session , data : UserLogin):
    user = get_user_by_username(db , data.username)
    if not user : # اگر یوزری با همچین یوزرنیمی نداشت
        raise HTTPException(status_code=404 , detail="User Not Found !")
    if not verify_password(data.password , user.password): # اگر پسورد ورودی با دیتابیس متفاوت بود
        raise HTTPException(status_code=404 , detail="User Not Found !")
    return user

