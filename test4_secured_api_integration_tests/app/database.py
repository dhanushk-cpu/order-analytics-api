import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Load .env file
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env", override=True)

DATABASE_URL = os.getenv("DATABASE_URL")

# Check whether password is available
print("DATABASE_URL loaded:", bool(DATABASE_URL))

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is missing")

engine = create_engine(
    DATABASE_URL,
    pool_size=5,
    max_overflow=10,
    echo=True
)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

from sqlalchemy.engine import make_url

url = make_url(DATABASE_URL)

print("Username:", url.username)
print("Password present:", url.password is not None)
print("Database:", url.database)

def get_db():
    db =SessionLocal()
    try:
        yield db
    finally:
        db.close()    