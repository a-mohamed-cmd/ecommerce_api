from fastapi import FastAPI
from database.Data_Base import get_db as conx
from routers import Users,authentication
import uvicorn

app=FastAPI()

get_db=conx()

app.include_router(authentication.router)
app.include_router(Users.routerUser)


if __name__=="__main__":
    uvicorn.run(app,host='192.168.43.129',port=8000)