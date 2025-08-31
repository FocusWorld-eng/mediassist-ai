from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from transformers import pipeline
import torch

app = FastAPI(title="MediAssist AI API")

# Initialize the zero-shot classification pipeline
classifier = pipeline("zero-shot-classification",
                     model="facebook/bart-large-mnli")

class SymptomRequest(BaseModel):
    symptoms: str

class TriageResponse(BaseModel):
    category: str
    confidence: float
    summary: str

TRIAGE_CATEGORIES = [
    "Emergency",
    "General Consultation",
    "Pharmacy",
    "Follow-up"
]

@app.post("/triage/", response_model=TriageResponse)
async def triage_symptoms(request: SymptomRequest):
    if not request.symptoms.strip():
        raise HTTPException(status_code=400, detail="Symptoms cannot be empty")
    
    # Classify symptoms using zero-shot classification
    result = classifier(
        request.symptoms,
        candidate_labels=TRIAGE_CATEGORIES,
        multi_label=False
    )
    
    # Get the top predicted category and its confidence
    category = result['labels'][0]
    confidence = result['scores'][0]
    
    # Generate a simple summary
    summary = f"Patient reports: {request.symptoms[:150]}..." if len(request.symptoms) > 150 else f"Patient reports: {request.symptoms}"
    
    return TriageResponse(
        category=category,
        confidence=confidence,
        summary=summary
    )
