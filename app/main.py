'''Main.py'''
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine
from models import *

Base.metadata.create_all(bind=engine)  # creates tables if they don't exist.
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from utils import (signup, login)
from schema import (UserCreate, UserResponse)

app = FastAPI(title = "Simple Todo App")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all for now
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#Sign up
@app.post("/users/signup/", response_model=UserResponse)
def register_user(payload: UserCreate, db: Session = Depends(get_db)):
    result = signup(
        db=db, 
        first_name=payload.first_name, 
        last_name=payload.last_name, 
        email=payload.email, 
        password=payload.password
    )
    if isinstance(result, dict) and result.get("status") == "error":
        raise HTTPException(status_code = 400, detail = result.get("message"))
        return result["data"]
    return result    
        
    