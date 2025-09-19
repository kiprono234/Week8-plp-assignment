# database.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Using SQLite for simplicity (file-based DB in project root)
DATABASE_URL = "sqlite:///./app.db"

# connect_args required only for SQLite
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Each request will use a new Session from SessionLocal()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
