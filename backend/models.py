"""
Data Models for Career Recommendation System
"""

from pydantic import BaseModel, Field
from typing import Dict, List, Optional, Literal
from enum import Enum

class CategoryType(str, Enum):
    ACADEMIC = "academic"
    SOFT_SKILL = "soft_skill"
    TECHNICAL = "technical"

class CriteriaType(str, Enum):
    BENEFIT = "benefit"
    COST = "cost"

class DemandLevel(str, Enum):
    VERY_HIGH = "very_high"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

class Criteria(BaseModel):
    id: str
    name: str
    category: CategoryType
    type: CriteriaType
    weight: float = 1.0

class CareerPath(BaseModel):
    id: str
    name: str
    description: str
    decision_matrix: Dict[str, float]
    required_skills: List[str] = []
    growth_potential: str = "medium"

class Question(BaseModel):
    id: str
    text: str
    category: Literal["academic", "skill", "interest"]
    criteria_id: Optional[str] = None
    options: Optional[List[str]] = None

class Rule(BaseModel):
    id: str
    antecedent: Dict[str, float]  # criteria_id -> threshold
    consequent: str  # career_id
    cf_expert: float = Field(ge=0.0, le=1.0)  # Expert certainty factor
    description: str
    priority: int = 1

class MarketInsight(BaseModel):
    career_id: str
    trending_skills: List[str]
    demand_level: DemandLevel
    average_salary: str
    job_growth: str = "stable"
    remote_friendly: bool = True

class UserInput(BaseModel):
    # Academic scores (0-100)
    academic_scores: Dict[str, float] = Field(default_factory=dict)
    academic_confidence: Dict[str, float] = Field(default_factory=dict)
    
    # Skill ratings (1-5)
    skill_ratings: Dict[str, float] = Field(default_factory=dict)
    skill_confidence: Dict[str, float] = Field(default_factory=dict)
    
    # Interest ratings (1-5)
    interest_ratings: Dict[str, float] = Field(default_factory=dict)
    interest_confidence: Dict[str, float] = Field(default_factory=dict)
    
    # Category weights
    criteria_weights: Dict[str, float] = {
        "academic": 0.4,
        "soft_skill": 0.3,
        "technical": 0.3
    }
    
    # Additional preferences
    preferred_work_style: Optional[str] = None  # "remote", "hybrid", "onsite"
    experience_level: Optional[str] = None  # "beginner", "intermediate", "advanced"
    salary_priority: Optional[float] = 0.5  # 0-1 scale

class Fact(BaseModel):
    """Represents a fact in the knowledge base"""
    id: str
    criteria_id: str
    value: float
    confidence: float
    source: str = "user_input"

class InferenceResult(BaseModel):
    """Result from forward chaining inference"""
    career_id: str
    cf_score: float
    fired_rules: List[str]
    justifications: List[str]
    confidence_level: str

class CareerRecommendation(BaseModel):
    career_id: str
    career_name: str
    description: str
    cf_score: float
    confidence_level: str
    match_percentage: float
    fired_rules: List[str]
    justifications: List[str]
    market_insights: Optional[MarketInsight] = None
    recommended_next_steps: List[str] = []

class UserProfileAnalysis(BaseModel):
    strengths: List[str]
    weaknesses: List[str]
    recommended_skills: List[str]
    personality_traits: List[str]
    learning_path: List[str]