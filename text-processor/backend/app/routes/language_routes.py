from fastapi import APIRouter, HTTPException
from app.database import get_database
from app.services.language_detector import LanguageDetector
from pydantic import BaseModel

router = APIRouter(prefix="/api/language", tags=["language"])
language_detector = LanguageDetector()

class TextInput(BaseModel):
    text: str

@router.post("/detect")
async def detect_language(input_data: TextInput):
    """Detect language of provided text"""
    try:
        result = language_detector.detect_language(input_data.text)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/detect-detailed")
async def detect_language_detailed(input_data: TextInput):
    """Get detailed language statistics"""
    try:
        result = language_detector.get_language_statistics(input_data.text)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/detect-chunks")
async def detect_language_chunks(input_data: TextInput, chunk_size: int = 500):
    """Detect language in chunks for multilingual documents"""
    try:
        result = language_detector.detect_language_chunks(input_data.text, chunk_size)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/supported")
async def get_supported_languages():
    """Get list of supported languages"""
    detector = LanguageDetector()
    return {
        "supported_languages": detector.language_names,
        "total_count": len(detector.language_names)
    }

@router.get("/stats")
async def get_language_statistics():
    """Get language usage statistics from database"""
    db = await get_database()
    
    pipeline = [
        {
            "$lookup": {
                "from": "analysis_results",
                "localField": "_id",
                "foreignField": "document_id",
                "as": "analysis"
            }
        },
        {
            "$unwind": "$analysis"
        },
        {
            "$group": {
                "_id": "$analysis.language.language_code",
                "count": {"$sum": 1},
                "language_name": {"$first": "$analysis.language.language_name"},
                "avg_confidence": {"$avg": "$analysis.language.confidence"}
            }
        },
        {
            "$sort": {"count": -1}
        }
    ]
    
    stats = []
    async for stat in db.text_documents.aggregate(pipeline):
        stats.append({
            "language_code": stat["_id"],
            "language_name": stat.get("language_name", "Unknown"),
            "document_count": stat["count"],
            "average_confidence": round(stat.get("avg_confidence", 0), 4)
        })
    
    return stats
