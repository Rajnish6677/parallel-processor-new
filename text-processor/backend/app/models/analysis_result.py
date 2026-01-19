from pydantic import BaseModel, Field
from typing import Optional, List, Dict
from datetime import datetime
from bson import ObjectId

class LanguageInfo(BaseModel):
    language_code: str
    language_name: str
    confidence: float
    all_detected_languages: Optional[List[Dict]] = []
    is_multilingual: Optional[bool] = False

class AnalysisResult(BaseModel):
    id: Optional[str] = Field(alias="_id", default=None)
    document_id: str
    language: Optional[LanguageInfo] = None  # Add this
    sentiment_score: float
    sentiment_label: str
    patterns_found: List[Dict[str, any]]
    keywords: List[str]
    analyzed_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True
        json_encoders = {ObjectId: str}

class AnalysisResultCreate(BaseModel):
    document_id: str
    language: Optional[Dict] = None  # Add this
    sentiment_score: float
    sentiment_label: str
    patterns_found: List[Dict[str, any]]
    keywords: List[str]
