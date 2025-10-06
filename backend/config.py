"""
Configuration and Environment Variables
"""

import os
from typing import Optional
from pydantic import BaseSettings

class Settings(BaseSettings):
    """Application settings"""
    
    # API Settings
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Career Recommendation System"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "Expert system for IT career recommendations using forward chaining and certainty factors"
    
    # CORS Settings
    ALLOWED_ORIGINS: list = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173"
    ]
    
    # Inference Engine Settings
    MIN_CF_THRESHOLD: float = 0.1  # Minimum certainty factor to consider
    MAX_RECOMMENDATIONS: int = 5
    MAX_JUSTIFICATIONS: int = 4
    
    # Logging
    LOG_LEVEL: str = "INFO"
    
    class Config:
        env_file = ".env"
        case_sensitive = True

# Create settings instance
settings = Settings()