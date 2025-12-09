'''Utils.py: Home to all functions'''
from sqlalchemy.orm import Session
from database import SessionLocal
from passlib.context import CryptContext
from models import User


 #---------------All User Functions ------------

 # setup password hashing with pbkdf2_sha256
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

 
def signup(db: Session, first_name, last_name, email, password):
    #check if user exists
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        return {"status": "error", "message": "user with email already exists"}
        
    #hash the password 
    hashed_password = pwd_context.hash(password)
    
    new_user = User(
        first_name=first_name,
        last_name=last_name,
        email=email,
        password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
    
#login
def login(db: Session, email:str, password:str):
    if User.authenticate(db, email, password):
        return {"status": "success", "message":"login successful"}
    return {"status": "error", "message": "Incorrect name or password"}
    
        
        
        