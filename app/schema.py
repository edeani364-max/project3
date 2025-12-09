'''Schema.py'''

from pydantic import BaseModel, EmailStr

#Shared feilds
class UserBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    
        
#For creating a new user
class UserCreate(UserBase):
    password: str
    
    
#For logging in   
class UserLogin(BaseModel):
    email: EmailStr
    password: str
    
    
#Response model (never expose passwords)
class UserResponse(UserBase):
    id: int
    
    class Config:
        orm_mode = True
    
    
    
    