from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1️⃣ Database URL
DATABASE_URL = "sqlite:///./test.db"  # SQLite file
# For PostgreSQL: "postgresql://user:password@localhost/dbname"

# 2️⃣ Engine
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}  # SQLite-specific
)

# 3️⃣ SessionLocal class (each endpoint uses this)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4️⃣ Base class (all models inherit from this)
Base = declarative_base()

# Dependency
#get db
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
