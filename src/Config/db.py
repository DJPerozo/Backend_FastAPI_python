from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os
load_dotenv()

DATABASE_URL= os.getenv('DATABASE_URL') 
SECRET_JWT= os.getenv('SECRET_JWT')

try:
    print('comenzando conexion a la DB')
    engine = create_engine(DATABASE_URL)
    SessionLocal = sessionmaker(autocommit= False, autoflush=False, bind=engine)
    Base = declarative_base()
except Exception as e :    
    print(f'Upps, ocurrido un error al conectarse a DB ❌😭')


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.commit()


def create_table ():
    Base.metadata.create_all(bind=engine)            