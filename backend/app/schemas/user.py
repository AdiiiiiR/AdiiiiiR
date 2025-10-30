from pydantic import BaseModel, EmailStr, constr
from datetime import date
from typing import Optional

class DoctorInfo(BaseModel):
    specialization: str
    license_number: str
    years_of_experience: int

class UserCreate(BaseModel):
    email: EmailStr
    password: constr(min_length=8)
    full_name: constr(min_length=2)
    date_of_birth: date
    gender: str
    phone_number: Optional[str] = None
    user_type: str
    doctor_info: Optional[DoctorInfo] = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str
