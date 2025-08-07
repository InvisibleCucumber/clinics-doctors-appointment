from app.user.config import SECRET_KEY , ALGORITHM , ACCESS_TOKEN_EXPIRE_MINUTES

from passlib.context import CryptContext
from jose import JWTError , jwt
from datetime import datetime , timedelta

pwd_context = CryptContext(schemes = ["bcrypt"] , deprecated = "auto")

def hash_password(password : str):
    return pwd_context.hash(password)

def verify_password(plain_pass , hashed_pass):
    return pwd_context.verify(plain_pass , hashed_pass)

def create_access_token(data : dict , expires_delta : timedelta = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp" : expire})
    return jwt.encode(to_encode , SECRET_KEY , algorithm=ALGORITHM)

def decode_token(token : str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None

# Test
print("security.py SECRET_KEY:", repr(SECRET_KEY))  
