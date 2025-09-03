from fastapi import APIRouter,Depends,HTTPException,status
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta
from sqlalchemy.orm import Session
import schemas,models,token_1,ForEmail
from database.Data_Base import get_db
from hashing import Hash

router = APIRouter(tags=['authentication'])

@router.post('/login')
def login(request:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    user = db.query(models.users).filter(models.users.Users_name == request.username).first()
    if not user:
        raise HTTPException (status_code = status.HTTP_404_NOT_FOUND,detail='Not Found this UserName')
    if not Hash.verify(user.Users_password,request.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Incorrect Password')
    access_token_expires = timedelta(minutes=token_1.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = token_1.create_access_token(
        data={"sub":user.Users_name}
    )
    return schemas.Token(access_token=access_token,token_type="bearer")
