from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import ASCENDING, TEXT
from app.config import settings

class Database:
    client: AsyncIOMotorClient = None
    
db = Database()

async def get_database():
    return db.client[settings.DATABASE_NAME]

async def connect_to_mongo():
    db.client = AsyncIOMotorClient(settings.MONGODB_URL)
    database = db.client[settings.DATABASE_NAME]
    
    # Create collections and indexes automatically
    collections = await database.list_collection_names()
    
    if "text_documents" not in collections:
        await database.create_collection("text_documents")
    
    if "analysis_results" not in collections:
        await database.create_collection("analysis_results")
    
    # Create text indexes for search
    text_docs = database["text_documents"]
    await text_docs.create_index([("content", TEXT), ("filename", TEXT)])
    await text_docs.create_index([("uploaded_at", ASCENDING)])
    
    analysis = database["analysis_results"]
    await analysis.create_index([("document_id", ASCENDING)])
    await analysis.create_index([("sentiment_score", ASCENDING)])
    
    print("✅ Database and collections initialized successfully")

async def close_mongo_connection():
    db.client.close()
    print("🔌 Database connection closed")
