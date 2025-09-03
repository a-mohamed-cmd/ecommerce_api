from sqlalchemy import Column,Integer,String,Boolean,DateTime,ForeignKey
from database.Data_Base import Base
from sqlalchemy.orm import relationship


class users (Base):
    __tablename__='Users'
    Users_ID=Column(Integer,primary_key=True,index=True)
    Users_name=Column(String)
    Users_password=Column(String)
    Users_email=Column(String)
    Users_phone=Column(String)
    Users_verfiycode=Column(Integer)
    Users_approve=Column(Integer)
    Users_create=Column(DateTime)
