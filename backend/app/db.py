"""
Database configuration and session management for SQLite
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# SQLite database URL
SQLITE_DATABASE_URL = "sqlite:///./travel_itinerary.db"

# Create SQLAlchemy engine
engine = create_engine(
    SQLITE_DATABASE_URL, 
    echo=True,  # Set to False in production
    connect_args={"check_same_thread": False}
)

# Create SessionLocal class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create Base class for models
Base = declarative_base()

def get_db():
    """
    Dependency function to get database session
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """
    Initialize database tables
    """
    # Import models to ensure they are registered with Base
    from app.models import ItineraryQuery, UserFeedback

    # Create all tables
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")

if __name__ == "__main__":
    init_db()
