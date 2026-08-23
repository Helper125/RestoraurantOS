from datetime import datetime

from pydantic import BaseModel, Field, EmailStr

class UserRegister(BaseModel):
    username: str = Field(min_length=3, max_length=100)
    email: EmailStr
    phone: str
    language: str
    password: str = Field(min_length=5, max_length=100)

class UserLogin(BaseModel):
    email: EmailStr
    password: str