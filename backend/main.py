import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TripRequest(BaseModel):
    destination: str
    days: int
    budget: str
    interests: str

@app.post("/generate-trip")
def generate_trip(data: TripRequest):

    prompt = f"""
    Create a detailed travel itinerary.

    Destination: {data.destination}
    Days: {data.days}
    Budget: {data.budget}
    Interests: {data.interests}

    Give:
    - Day-wise plan
    - Places to visit
    - Food suggestions
    - Estimated spending
    """

    response = model.generate_content(prompt)

    return {"itinerary": response.text}