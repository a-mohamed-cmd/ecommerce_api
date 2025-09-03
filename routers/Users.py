from fastapi import APIRouter,Depends,status
from sqlalchemy.orm import Session
import schemas,repository.users,oAut2
from database.Data_Base import get_db as conx


routerUser=APIRouter(
    prefix='/SignUp',
    tags=['users']
)

get_db=conx

@routerUser.post('/',response_model=schemas.Users,status_code=status.HTTP_201_CREATED)
def create(request:schemas.Users,db:Session=Depends(get_db)
           ,current_user:schemas.Users=Depends(oAut2.get_current_user)):
    return repository.users.create(request,db)

@routerUser.post('/verify',response_model=schemas.verfiy
                ,status_code=status.HTTP_200_OK)
def verifyCode(request:schemas.verfiy,db:Session=Depends(get_db)
           ,current_user:schemas.ShowUsers=Depends(oAut2.get_current_user)):
    return repository.users.verifyCode(request,db)
