
"""
AI integration for travel itinerary generation
Migrated to Groq API (https://api.groq.com/openai/v1/chat/completions)
"""

import json
import os
import random
import asyncio
import time
from typing import List, Optional
from dataclasses import asdict

# Use the Groq client if available
try:
    from groq import Groq
    GROQ_AVAILABLE = True
except Exception:
    GROQ_AVAILABLE = False

from app.schemas import ItineraryRequest, ItineraryOption, DayItinerary, ActivityDetail

class AIItineraryGenerator:
    """
    AI-powered itinerary generation service using Groq API.
    Falls back to mock generation if GROQ_API_KEY not provided or Groq client not installed.
    """

    def __init__(self):
        self.groq_api_key = os.getenv("GROQ_API_KEY")
        self.use_groq = bool(self.groq_api_key) and GROQ_AVAILABLE
        if self.use_groq:
            # initialize Groq client
            self.client = Groq(api_key=self.groq_api_key)
        else:
            self.client = None

        # Model recommendation (can be overridden)
        self.model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
        self.max_tokens = int(os.getenv("GROQ_MAX_TOKENS", "2000"))
        self.temperature = float(os.getenv("GROQ_TEMPERATURE", "0.7"))

    async def generate_itinerary(self, request: ItineraryRequest) -> List[ItineraryOption]:
        """
        Public entry point to generate itineraries. Uses Groq if available, else falls back to mock data.
        """
        if self.use_groq:
            return await self._generate_with_groq(request)
        else:
            return self._generate_mock_itinerary(request)

    async def _generate_with_groq(self, request: ItineraryRequest) -> List[ItineraryOption]:
        """
        Generate itinerary using Groq chat completions endpoint.
        Uses asyncio.to_thread to run the synchronous Groq client without blocking the event loop.
        """
        prompt = self._create_prompt(request)

        # Prepare messages in OpenAI-compatible format
        messages = [
            {"role": "system", "content": "You are a professional travel planner AI. Provide a JSON response matching the specified schema."},
            {"role": "user", "content": prompt}
        ]

        # Retry wrapper to handle transient errors / rate limits
        attempt = 0
        max_attempts = 3
        backoff_base = 1.5

        last_exception = None
        while attempt < max_attempts:
            attempt += 1
            try:
                # Call Groq client in a thread to avoid blocking
                def call_groq():
                    return self.client.chat.completions.create(
                        messages=messages,
                        model=self.model,
                        max_tokens=self.max_tokens,
                        temperature=self.temperature
                    )
                response = await asyncio.to_thread(call_groq)

                # Normalize response to string containing AI text
                ai_text = self._extract_text_from_groq_response(response)
                if not ai_text or ai_text.strip() == "":
                    raise ValueError("Empty AI response from Groq.")

                # Parse and return structured itinerary
                parsed = self._parse_ai_response(ai_text, request)
                return parsed

            except Exception as e:
                last_exception = e
                # Basic retry for network/rate errors with exponential backoff
                sleep_secs = backoff_base ** attempt
                print(f"[AIItineraryGenerator] Attempt {attempt} failed: {e}. Retrying in {sleep_secs:.1f}s...")
                await asyncio.sleep(sleep_secs)

        # If all retries failed, log and return mock data
        print(f"[AIItineraryGenerator] All attempts failed. Returning mock itinerary. Last error: {last_exception}")
        return self._generate_mock_itinerary(request)

    def _extract_text_from_groq_response(self, response) -> str:
        """
        Extract text content from Groq response, handling multiple possible shapes.
        """
        try:
            # Common pattern: response.choices[0].message.content
            if hasattr(response, 'choices'):
                choices = response.choices
                if isinstance(choices, (list, tuple)) and len(choices) > 0:
                    first = choices[0]
                    # Try message.content
                    if hasattr(first, 'message') and getattr(first.message, 'content', None):
                        return first.message.content
                    # Try text property
                    if hasattr(first, 'text') and first.text:
                        return first.text
                    # Fallback to dict-like access
                    if isinstance(first, dict):
                        if first.get('message', {}).get('content'):
                            return first['message']['content']
                        if first.get('text'):
                            return first.get('text')
            # If response is a dict-like object:
            if isinstance(response, dict):
                choices = response.get('choices') or []
                if choices:
                    first = choices[0]
                    if isinstance(first, dict):
                        msg = first.get('message') or {}
                        if isinstance(msg, dict) and msg.get('content'):
                            return msg.get('content')
                        if first.get('text'):
                            return first.get('text')
            # Last resort: convert entire response to string
            return str(response)
        except Exception as e:
            print(f"[AIItineraryGenerator] Error extracting text from Groq response: {e}")
            return str(response)

    def _parse_ai_response(self, ai_response: str, request: ItineraryRequest) -> List[ItineraryOption]:
        """
        Parse AI response into structured itinerary options.
        Keeps the previous robust JSON extraction logic but with better error handling.
        """
        try:
            json_start = ai_response.find('{')
            json_end = ai_response.rfind('}') + 1

            if json_start != -1 and json_end > json_start:
                json_str = ai_response[json_start:json_end].strip()
                parsed_data = json.loads(json_str)

                options = []
                for option_data in parsed_data.get('options', []):
                    days = []
                    for day_data in option_data.get('days', []):
                        activities = [
                            ActivityDetail(**activity)
                            for activity in day_data.get('activities', [])
                        ]
                        days.append(DayItinerary(
                            day=day_data['day'],
                            activities=activities,
                            total_cost=day_data.get('total_cost', sum(a.cost for a in activities))
                        ))

                    options.append(ItineraryOption(
                        title=option_data['title'],
                        description=option_data.get('description', ''),
                        total_budget=option_data.get('total_budget', request.budget),
                        days=days,
                        highlights=option_data.get('highlights', []),
                        tips=option_data.get('tips', [])
                    ))

                return options[:3]

        except Exception as e:
            print(f"⚠ Error parsing AI response: {e}")

        # If parsing fails, return a mock itinerary rather than raising
        return self._generate_mock_itinerary(request)

    def _create_prompt(self, request: ItineraryRequest) -> str:
        """
        Creates the user prompt sent to the model.
        """
        pref_list = request.preferences or []
        preferences_str = ", ".join(pref_list) if isinstance(pref_list, (list, tuple)) else str(pref_list)
        prompt = f"""Generate up to 3 itinerary options for the destination '{request.destination}'.
Include day-by-day plans for {request.duration} day(s), costs (in local currency), suggested hotels, and brief travel tips.
Return ONLY valid JSON with a top-level 'options' array matching the following example structure:

{{
  "options": [
    {{
      "title": "Sample title",
      "description": "Short description",
      "total_budget": {request.budget},
      "highlights": ["..."],
      "tips": ["..."],
      "days": [
        {{
          "day": 1,
          "activities": [
            {{"activity": "Example activity", "cost": 500, "time": "09:00-11:00", "notes": "..."}}
          ],
          "total_cost": 500
        }}
      ]
    }}
  ]
}}

Preferences: {preferences_str}
Please ensure output is strict JSON (no surrounding markdown) to simplify parsing.
"""
        return prompt

    def _generate_mock_itinerary(self, request: ItineraryRequest) -> List[ItineraryOption]:
        """Generate deterministic mock itinerary (used as fallback)."""
        destination = request.destination or "Unknown"
        # Simple deterministic mock generator kept from original project
        days = []
        for day in range(1, max(1, int(request.duration or 1)) + 1):
            activities = [
                ActivityDetail(activity=f"Sample activity {i} in {destination}", cost=100 * i, time="09:00-12:00", notes="")
                for i in range(1, 3)
            ]
            days.append(DayItinerary(day=day, activities=activities, total_cost=sum(a.cost for a in activities)))

        option = ItineraryOption(
            title=f"Mock itinerary for {destination}",
            description=f"A simple fallback itinerary for {destination}.",
            total_budget=request.budget,
            days=days,
            highlights=[a.activity for a in days[0].activities[:2]] if days else [],
            tips=["This is a mock itinerary; set GROQ_API_KEY to get real AI-generated plans."]
        )
        return [option]
