"""
Career Recommendation System Backend
===================================

A Python-based expert system for career recommendation using:
- Forward Chaining inference engine
- Certainty Factor (CF) calculations
- Multiple Criteria Decision Making (MCDM)
- REST API with FastAPI

Author: AI Assistant
Version: 1.0
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Optional
import uvicorn
from inference_engine import CareerInferenceEngine
from knowledge_base import KnowledgeBase
from models import UserInput, CareerRecommendation

app = FastAPI(
    title="Career Recommendation API",
    description="Expert system for IT career recommendations",
    version="1.0.0"
)

# CORS middleware untuk frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize knowledge base dan inference engine
kb = KnowledgeBase()
inference_engine = CareerInferenceEngine(kb)

@app.get("/")
async def root():
    return {"message": "Career Recommendation System API", "version": "1.0.0"}

@app.get("/careers")
async def get_careers():
    """Mendapatkan daftar semua career paths yang tersedia"""
    return {"careers": kb.get_all_careers()}

@app.get("/criteria")
async def get_criteria():
    """Mendapatkan daftar semua kriteria evaluasi"""
    return {"criteria": kb.get_all_criteria()}

@app.get("/questions")
async def get_questions():
    """Mendapatkan daftar pertanyaan untuk assessment"""
    return {"questions": kb.get_all_questions()}

@app.post("/recommend", response_model=List[CareerRecommendation])
async def get_career_recommendations(user_input: UserInput):
    """
    Mendapatkan rekomendasi karir berdasarkan input user
    menggunakan forward chaining dan certainty factor
    """
    try:
        recommendations = inference_engine.infer_career_recommendations(user_input)
        return recommendations
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing recommendations: {str(e)}")

@app.post("/analyze")
async def analyze_user_profile(user_input: UserInput):
    """
    Menganalisis profil user dan memberikan insight detail
    """
    try:
        analysis = inference_engine.analyze_user_profile(user_input)
        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing profile: {str(e)}")

@app.get("/market-insights/{career_id}")
async def get_market_insights(career_id: str):
    """Mendapatkan insight pasar untuk career tertentu"""
    insights = kb.get_market_insights(career_id)
    if not insights:
        raise HTTPException(status_code=404, detail="Career not found")
    return insights

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)