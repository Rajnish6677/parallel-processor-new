from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import connect_to_mongo, close_mongo_connection
from app.routes import text_routes, analysis_routes, search_routes, language_routes

app = FastAPI(title="Text Processor API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Startup and shutdown events
@app.on_event("startup")
async def startup_event():
    await connect_to_mongo()

@app.on_event("shutdown")
async def shutdown_event():
    await close_mongo_connection()

# Include routers
app.include_router(text_routes.router)
app.include_router(analysis_routes.router)
app.include_router(search_routes.router)
app.include_router(language_routes.router)  # Add this

@app.get("/")
async def root():
    return {"message": "Text Processor API is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
