"""
Pydantic schemas for request/response validation
"""

from pydantic import BaseModel, Field, validator
from typing import List, Optional, Dict, Any
from datetime import datetime

class ItineraryRequest(BaseModel):
    """
    Schema for itinerary generation request
    """
    destination: str = Field(..., min_length=2, max_length=100, description="Travel destination")
    duration: int = Field(..., ge=1, le=30, description="Number of days (1-30)")
    budget: float = Field(..., ge=100, description="Budget in INR")
    preferences: List[str] = Field(default=[], description="Travel preferences")

    @validator('preferences')
    def validate_preferences(cls, v):
        valid_prefs = {'adventure', 'religious', 'nature', 'food', 'cultural', 'shopping'}
        for pref in v:
            if pref.lower() not in valid_prefs:
                raise ValueError(f'Invalid preference: {pref}. Valid options: {valid_prefs}')
        return [pref.lower() for pref in v]

    class Config:
        json_schema_extra = {
            "example": {
                "destination": "Delhi",
                "duration": 3,
                "budget": 15000,
                "preferences": ["cultural", "food"]
            }
        }

class ActivityDetail(BaseModel):
    """
    Schema for individual activity in itinerary
    """
    time: str
    activity: str
    cost: float
    tip: Optional[str] = None  
    category: Optional[str] = None

class DayItinerary(BaseModel):
    """
    Schema for single day itinerary
    """
    day: int
    date: Optional[str] = None
    activities: List[ActivityDetail]
    total_cost: float

class ItineraryOption(BaseModel):
    """
    Schema for single itinerary option
    """
    title: str
    description: str
    total_budget: float
    days: List[DayItinerary]
    highlights: List[str] = []
    tips: List[str] = []

class ItineraryResponse(BaseModel):
    """
    Schema for complete itinerary response
    """
    query_id: int
    destination: str
    duration: int
    budget: float
    preferences: List[str]
    options: List[ItineraryOption]
    generated_at: datetime

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }

class PDFRequest(BaseModel):
    """
    Schema for PDF generation request
    """
    query_id: int
    option_index: int = Field(..., ge=0, description="Index of itinerary option to generate PDF for")

class FeedbackRequest(BaseModel):
    """
    Schema for user feedback
    """
    query_id: int
    rating: Optional[int] = Field(None, ge=1, le=5, description="Rating from 1-5")
    feedback_text: Optional[str] = Field(None, max_length=1000, description="Feedback text")

class HealthResponse(BaseModel):
    """
    Schema for health check response
    """
    status: str
    timestamp: datetime
    version: str = "1.0.0"
