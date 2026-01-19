from fastapi import APIRouter, HTTPException, UploadFile, File
from app.database import get_database
from app.services.text_processor import TextProcessorService
from typing import List
from bson import ObjectId
from datetime import datetime

router = APIRouter(prefix="/api/texts", tags=["texts"])
text_service = TextProcessorService()

@router.post("/upload")
async def upload_text(file: UploadFile = File(...)):
    """Upload and process text file"""
    try:
        content = await file.read()
        text_content = content.decode('utf-8')
        
        db = await get_database()
        
        # Process text
        analysis = await text_service.process_text(text_content)
        
        # Save document
        document = {
            "filename": file.filename,
            "content": text_content,
            "word_count": analysis["word_count"],
            "language": analysis["language"]["language_code"],  # Add language
            "uploaded_at": datetime.utcnow()
        }
        
        result = await db.text_documents.insert_one(document)
        document_id = str(result.inserted_id)
        
        # Save analysis
        analysis_doc = {
            "document_id": document_id,
            "language": analysis["language"],  # Save full language info
            "sentiment_score": analysis["sentiment_score"],
            "sentiment_label": analysis["sentiment_label"],
            "patterns_found": analysis["patterns_found"],
            "keywords": analysis["keywords"],
            "analyzed_at": datetime.utcnow()
        }
        
        await db.analysis_results.insert_one(analysis_doc)
        
        return {
            "document_id": document_id,
            "filename": file.filename,
            "analysis": analysis
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/")
async def get_all_texts():
    """Get all text documents"""
    db = await get_database()
    documents = []
    
    async for doc in db.text_documents.find().sort("uploaded_at", -1):
        doc["_id"] = str(doc["_id"])
        documents.append(doc)
    
    return documents

@router.get("/{document_id}")
async def get_text_by_id(document_id: str):
    """Get specific text document"""
    db = await get_database()
    
    document = await db.text_documents.find_one({"_id": ObjectId(document_id)})
    
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    document["_id"] = str(document["_id"])
    return document

@router.delete("/{document_id}")
async def delete_text(document_id: str):
    """Delete text document and its analysis"""
    db = await get_database()
    
    result = await db.text_documents.delete_one({"_id": ObjectId(document_id)})
    await db.analysis_results.delete_many({"document_id": document_id})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Document not found")
    
    return {"message": "Document deleted successfully"}

@router.get("/stats")
async def get_database_stats():
    """Get database statistics including language distribution"""
    db = await get_database()
    
    total_docs = await db.text_documents.count_documents({})
    total_analyses = await db.analysis_results.count_documents({})
    
    # Sentiment distribution
    sentiment_stats = {}
    async for stat in db.analysis_results.aggregate([
        {"$group": {"_id": "$sentiment_label", "count": {"$sum": 1}}}
    ]):
        sentiment_stats[stat["_id"]] = stat["count"]
    
    # Language distribution
    language_stats = {}
    async for stat in db.text_documents.aggregate([
        {"$group": {"_id": "$language", "count": {"$sum": 1}}}
    ]):
        language_stats[stat["_id"]] = stat["count"]
    
    # Total words processed
    total_words = 0
    async for doc in db.text_documents.find():
        total_words += doc.get("word_count", 0)
    
    return {
        "total_documents": total_docs,
        "total_analyses": total_analyses,
        "total_words_processed": total_words,
        "sentiment_distribution": sentiment_stats,
        "language_distribution": language_stats
    }
