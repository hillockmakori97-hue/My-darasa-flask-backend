from fastapi import FastAPI
from models import User,Staff,Student,Base,Department
from sqlalchemy.orm import Session
from sqlalchemy import create_engine,select,insert
from data_schemas import StudentPost

app=FastAPI()
engine = create_engine("sqlite:/// schooldatabase", echo=True)
Base.metadata.create_all(engine)
session=Session(engine)

@app.get('/')
def home():
    return {'welcome':'hello world'}


@app.get('/student')
def student():
    query=select(Student)
    students=session.scalars(query).fetchall()
    return students

@app.post('/student')
def add_student(student:StudentPost):
    query=insert(User).values(
        name=student.name,
        phone=student.phone,
        status=student.status
    ).returning(User.id)
    id=session.scalars(query).first()
    session.commit()
    print(id)
    student=Student(
        name=student.name,
        phone=student.phone,
        user_id=id,
        group=student.group,
        status=student.status
    )
    session.add(student)
    session.commit()


@app.get('/staff')
def get_staff():
    query=select(Staff)
    staff=session.scalars(query).fetchall() 
    return staff
