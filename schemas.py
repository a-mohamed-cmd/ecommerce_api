from pydantic import BaseModel
from typing import Optional,List
from datetime import datetime

class Users (BaseModel):
    Users_name:str
    Users_password:str
    Users_email:str
    Users_phone:str
    Users_verfiycode:Optional[int]
    Users_approve: int
    Users_create:datetime

class ShowUsers (BaseModel):
    Users_name:str
    Users_email:str
    Users_phone:str   
    Users_create:datetime
    Users_verfiycode:int
    Users_approve:int
    class Config():
        from_attributes=True

class login(BaseModel):
    username: str
    password:str

class Token (BaseModel):
    access_token :str
    token_type:str

class TokenData(BaseModel):
    username: Optional[str] = None

class verfiy(BaseModel):
    email: str
    verfiycod:int
    