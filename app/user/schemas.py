from pydantic import BaseModel

class UserBase(BaseModel):
    username : str

class UserLogin(UserBase):
    password : str

class UserSignUp(UserBase):
    name : str
    password : str

class UserOut(UserBase):
    id : int
    name : str

    class Config :
        from_attributes = True
        