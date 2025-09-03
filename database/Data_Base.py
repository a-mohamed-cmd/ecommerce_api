from sqlmodel import Field, Session, SQLModel, create_engine, select
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base


class DatabaseConfig:
    database = 'Ecommerce'
    username = 'mohamed'
    password = '125630'
    server = '192.168.43.129\\sqlexpress'

DATABASE_URL = f"mssql+pyodbc://{DatabaseConfig.username}:{DatabaseConfig.password}@{DatabaseConfig.server}/{DatabaseConfig.database}?driver=ODBC+Driver+17+for+SQL+Server"


connect_args = {"check_same_thread": False}
engine = create_engine(DATABASE_URL, connect_args=connect_args)

sessionlocal = sessionmaker(bind=engine,autocommit=False,autoflush=False)

Base=declarative_base()

def get_db():
    db= sessionlocal()
    try:    
        yield db
    finally:
        db.close()