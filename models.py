from typing import List
from typing import Optional
from sqlalchemy import ForeignKey
from sqlalchemy import String,Integer,Boolean
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "Users"
    id: Mapped[int] = mapped_column(Integer,primary_key=True)
    Name: Mapped[str]=mapped_column(String)
    Phone_Number:Mapped[str]=mapped_column(String)
    Status:Mapped[str]=mapped_column(String)


class Student(Base):
    __tablename__="Students"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    Name:Mapped[int]=mapped_column(Integer)
    Phone:Mapped[str]=mapped_column(String)
    # subjects:Mapped[list]=mapped_column(List)
    group:Mapped[str]=mapped_column(String,)
    isAccess:Mapped[bool]=mapped_column(Boolean)


class Staff(Base):
    __tablename__="Staff"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    name:Mapped[str]=mapped_column(String)
    phone_number :Mapped[str]=mapped_column(String)
    status:Mapped[str]=mapped_column(String)

class Subject(Base):
    __tablename__="Subjects"
    id :Mapped[int]=mapped_column(Integer,primary_key=True)
    subject_code:Mapped[str]=mapped_column(String)

class Department(Base):
    __tablename__="Departments"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    name:Mapped[str]=mapped_column(String)




