from pydantic import BaseModel
class Users(BaseModel):
    name: str
    email: str
    phone: str
    password: str
    country: str
    class Config:
        orm_mode = True
class Response(BaseModel):
    name: str
    email: str
    phone: str
    class Config:
        orm_mode = True
class Login(BaseModel):
    email: str
    password: str
    class Config:
        orm_mode = True
