
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is missing from .env")

engine = create_engine(
    DATABASE_URL,
    echo=True
)

sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


with engine.connect() as connection:
    print("Supabase connected successfully!")



def getdb():
    db = sessionlocal()
    try:
        yield db 
    finally:
        db.close()
    
class Base(DeclarativeBase):
    pass