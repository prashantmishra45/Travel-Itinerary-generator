"""
SQLAlchemy database models for Travel Itinerary Generator
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, Text, JSON
from sqlalchemy.sql import func
from app.db import Base

class ItineraryQuery(Base):
    """
    Model to store user queries and generated responses
    """
    __tablename__ = "itinerary_queries"

    id = Column(Integer, primary_key=True, index=True)
    destination = Column(String, nullable=False)
    duration = Column(Integer, nullable=False)  # Number of days
    budget = Column(Float, nullable=False)
    preferences = Column(JSON, nullable=True)  # Store as JSON array
    generated_itinerary = Column(JSON, nullable=True)  # Store complete response
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    def __repr__(self):
        return f"<ItineraryQuery(id={self.id}, destination='{self.destination}', duration={self.duration})>"

class UserFeedback(Base):
    """
    Model to store user feedback on generated itineraries
    """
    __tablename__ = "user_feedback"

    id = Column(Integer, primary_key=True, index=True)
    query_id = Column(Integer, nullable=False)  # Reference to ItineraryQuery
    rating = Column(Integer, nullable=True)  # 1-5 rating
    feedback_text = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    def __repr__(self):
        return f"<UserFeedback(id={self.id}, query_id={self.query_id}, rating={self.rating})>"
