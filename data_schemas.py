from pydantic import BaseModel

class StudentPost(BaseModel):
    name:str
    phone:str
    group:str
    status:str


class StaffPost(BaseModel):
    name:str
    phone:str
    status:str
    # Add staff id later when you add registration to generate staff ids


