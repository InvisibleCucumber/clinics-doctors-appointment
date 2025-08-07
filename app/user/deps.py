from fastapi import Depends , HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError , jwt
from app.user.config import SECRET_KEY , ALGORITHM
from app.database.db import SessionLocal
from app.user.crud import get_user_by_username # بعدا باید نوشته شود

# Routh Protecter
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

# Authinticate User
def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None: # مشکل از یوزر نیم باشد
            raise HTTPException(status_code=401, detail="Invalid token")
    except JWTError:  # مشکل از توکن باشد
        raise HTTPException(status_code=401, detail="Invalid token")

    db = SessionLocal()
    user = get_user_by_username(db, username)
    # if user is None or not user.active:
    #     raise HTTPException(status_code=401, detail="User not found or inactive")
    return user  # در صورتی که مشکلی نباشد یوزرر رو بر می گرداند
