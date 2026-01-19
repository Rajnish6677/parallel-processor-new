from fastapi import APIRouter, Query
from app.database import get_database
from typing import Optional

router = APIRouter(prefix="/api/search", tags=["search"])

@router.get("/")
async def search_texts(
    query: str = Query(..., min_length=1),
    sentiment: Optional[str] = None
):
    """Search text documents by content or sentiment"""
    db = await get_database()
    
    # Text search
    search_filter = {"$text": {"$search": query}}
    
    documents = []
    async for doc in db.text_documents.find(search_filter):
        doc_id = str(doc["_id"])
        doc["_id"] = doc_id
        
        # Get analysis if sentiment filter provided
        if sentiment:
            analysis = await db.analysis_results.find_one({
                "document_id": doc_id,
                "sentiment_label": sentiment
            })
            if analysis:
                doc["analysis"] = {
                    "sentiment_score": analysis["sentiment_score"],
                    "sentiment_label": analysis["sentiment_label"],
                    "keywords": analysis["keywords"]
                }
                documents.append(doc)
        else:
            analysis = await db.analysis_results.find_one({"document_id": doc_id})
            if analysis:
                doc["analysis"] = {
                    "sentiment_score": analysis["sentiment_score"],
                    "sentiment_label": analysis["sentiment_label"],
                    "keywords": analysis["keywords"]
                }
            documents.append(doc)
    
    return documents
