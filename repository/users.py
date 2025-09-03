import schemas,models,ForEmail
from sqlalchemy.orm import Session 
from sqlalchemy.exc import IntegrityError
from hashing import Hash
from fastapi import HTTPException,status
import random
verifyCode = random.randint(10000,99999)

def create(request:schemas.Users,db:Session):
    request.Users_password=Hash.bcrypt(request.Users_password)
    request.Users_verfiycode= verifyCode
    newuser=models.users(**request.model_dump())
    try:
        db.add(newuser)
        db.commit()
        db.refresh(newuser)
        ForEmail.send_email(newuser.Users_email,verifyCode,newuser.Users_name)
        return (newuser)
    except IntegrityError:
        raise HTTPException(status_code=400,detail="Email is already Exists")
    
def verifyCode(request:schemas.verfiy ,db:Session):
    user=db.query(models.users).filter(models.users.Users_email==request.email).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,detail=f'its {request.email} User is not Found')
    
    if user.Users_verfiycode == request.verfiycod:
        user.Users_approve== 1
        db.commit  
        db.refresh(user)
        raise HTTPException(status_code= status.HTTP_200_OK,detail= f'its verify code is successfly')
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail= f'its verify code is wrong')
        