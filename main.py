from fastapi import FastAPI
from models import User,Staff,Student,Base,Department
from sqlalchemy.orm import Session
from sqlalchemy import create_engine,select,insert

app=FastAPI()
engine = create_engine("sqlite:/// schooldatabase", echo=True)
Base.metadata.create_all(engine)
session=Session(engine)

@app.get('/')
def home():
    return {'welcome':'hello world'}


