"""
FastAPI routes for Travel Itinerary Generator API
"""

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse, StreamingResponse
from sqlalchemy.orm import Session
from typing import List
import json
import io
from datetime import datetime

from app.db import get_db
from app.models import ItineraryQuery, UserFeedback
from app.schemas import (
    ItineraryRequest, ItineraryResponse, PDFRequest, 
    FeedbackRequest, HealthResponse, ItineraryOption
)
from app.ai import AIItineraryGenerator
from app.pdf_generator import PDFGenerator

router = APIRouter()
ai_generator = AIItineraryGenerator()
pdf_generator = PDFGenerator()

@router.post("/generate-itinerary", response_model=ItineraryResponse)
async def generate_itinerary(
    request: ItineraryRequest, 
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """
    Generate travel itinerary based on user preferences
    """
    try:
        # Generate itinerary using AI
        options = await ai_generator.generate_itinerary(request)

        # Save query to database
        db_query = ItineraryQuery(
            destination=request.destination,
            duration=request.duration,
            budget=request.budget,
            preferences=request.preferences,
            generated_itinerary={
                "options": [option.dict() for option in options]
            }
        )

        db.add(db_query)
        db.commit()
        db.refresh(db_query)

        # Create response
        response = ItineraryResponse(
            query_id=db_query.id,
            destination=request.destination,
            duration=request.duration,
            budget=request.budget,
            preferences=request.preferences,
            options=options,
            generated_at=datetime.now()
        )

        return response

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating itinerary: {str(e)}")

@router.get("/itinerary/{query_id}", response_model=ItineraryResponse)
async def get_itinerary(query_id: int, db: Session = Depends(get_db)):
    """
    Retrieve previously generated itinerary
    """
    db_query = db.query(ItineraryQuery).filter(ItineraryQuery.id == query_id).first()

    if not db_query:
        raise HTTPException(status_code=404, detail="Itinerary not found")

    # Reconstruct response from database
    options_data = db_query.generated_itinerary.get("options", [])
    options = [ItineraryOption(**option) for option in options_data]

    response = ItineraryResponse(
        query_id=db_query.id,
        destination=db_query.destination,
        duration=db_query.duration,
        budget=db_query.budget,
        preferences=db_query.preferences,
        options=options,
        generated_at=db_query.created_at
    )

    return response

@router.post("/download-pdf")
async def download_pdf(request: PDFRequest, db: Session = Depends(get_db)):
    """
    Generate and download PDF for specific itinerary option
    """
    # Get itinerary from database
    db_query = db.query(ItineraryQuery).filter(ItineraryQuery.id == request.query_id).first()

    if not db_query:
        raise HTTPException(status_code=404, detail="Itinerary not found")

    options_data = db_query.generated_itinerary.get("options", [])

    if request.option_index >= len(options_data):
        raise HTTPException(status_code=400, detail="Invalid option index")

    selected_option = options_data[request.option_index]

    try:
        # Generate PDF
        pdf_buffer = pdf_generator.generate_itinerary_pdf(
            destination=db_query.destination,
            duration=db_query.duration,
            budget=db_query.budget,
            option_data=selected_option
        )

        # Create filename
        filename = f"itinerary_{db_query.destination}_{request.option_index + 1}.pdf"

        # Return PDF as streaming response
        return StreamingResponse(
            io.BytesIO(pdf_buffer),
            media_type="application/pdf",
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating PDF: {str(e)}")

@router.post("/feedback")
async def submit_feedback(request: FeedbackRequest, db: Session = Depends(get_db)):
    """
    Submit user feedback for generated itinerary
    """
    # Verify query exists
    db_query = db.query(ItineraryQuery).filter(ItineraryQuery.id == request.query_id).first()

    if not db_query:
        raise HTTPException(status_code=404, detail="Itinerary not found")

    # Save feedback
    feedback = UserFeedback(
        query_id=request.query_id,
        rating=request.rating,
        feedback_text=request.feedback_text
    )

    db.add(feedback)
    db.commit()

    return {"message": "Feedback submitted successfully"}

@router.get("/destinations")
async def get_popular_destinations():
    """
    Get list of popular travel destinations
    """
    destinations = [
        {"name": "Delhi", "country": "India", "type": "Cultural"},
        {"name": "Mumbai", "country": "India", "type": "Metropolitan"},
        {"name": "Goa", "country": "India", "type": "Beach"},
        {"name": "Kerala", "country": "India", "type": "Nature"},
        {"name": "Rajasthan", "country": "India", "type": "Heritage"},
        {"name": "Himachal Pradesh", "country": "India", "type": "Adventure"},
        {"name": "Tamil Nadu", "country": "India", "type": "Temple"},
        {"name": "Karnataka", "country": "India", "type": "Tech & Nature"},
        {"name": "Uttarakhand", "country": "India", "type": "Spiritual"},
        {"name": "Andhra Pradesh", "country": "India", "type": "Historical"}
    ]

    return {"destinations": destinations}

@router.get("/health", response_model=HealthResponse)
async def health_check():
    """
    Health check endpoint
    """
    return HealthResponse(
        status="healthy",
        timestamp=datetime.now(),
        version="1.0.0"
    )
