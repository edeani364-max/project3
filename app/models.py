'''Models.py: Home to all Models and methods'''
from sqlalchemy import Column, Integer, String, Boolean, Date, Time
from database import Base
from sqlalchemy.orm import Session

#All models

#User
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    
    #------Instance methods-----------
    #check password
    def check_password(self, raw_password) -> bool:
        from utils import pwd_context
        return pwd_context.verify(raw_password, self.password)
        
        
    
    #get full name 
    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"
    
    
    #-----------Class methods-----------   
    #Authenticate user
    @classmethod
    def authenticate(cls, db: Session, email, password):
        user = db.query(cls).filter(cls.email==email).first()
        if user and user.check_password(password):
            return user
        return None
    
    
    
        
        
        
        
        
        
        
        
        