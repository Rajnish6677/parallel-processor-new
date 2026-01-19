from fastapi import APIRouter, HTTPException
from app.database import get_database
from bson import ObjectId

router = APIRouter(prefix="/api/analysis", tags=["analysis"])

@router.get("/{document_id}")
async def get_analysis(document_id: str):
    """Get analysis results for a document"""
    db = await get_database()
    
    analysis = await db.analysis_results.find_one({"document_id": document_id})
    
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    analysis["_id"] = str(analysis["_id"])
    return analysis

@router.get("/")
async def get_all_analyses():
    """Get all analysis results"""
    db = await get_database()
    analyses = []
    
    async for analysis in db.analysis_results.find().sort("analyzed_at", -1):
        analysis["_id"] = str(analysis["_id"])
        analyses.append(analysis)
    
    return analyses
