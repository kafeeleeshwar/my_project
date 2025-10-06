from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Replace with your DB URL (examples below)
DATABASE_URL = "sqlite:///hotel.db"  # For SQLite

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)