from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

from app.routers import users, trips, destinations, accommodations, restaurants, recommendations
from app.database import connect_to_mongo, close_mongo_connection

load_dotenv()

app = FastAPI(
    title="Tourist Plan Guide API",
    description="API for Tourist Plan Guide application",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(trips.router, prefix="/api/trips", tags=["trips"])
app.include_router(destinations.router, prefix="/api/destinations", tags=["destinations"])
app.include_router(accommodations.router, prefix="/api/accommodations", tags=["accommodations"])
app.include_router(restaurants.router, prefix="/api/restaurants", tags=["restaurants"])
app.include_router(recommendations.router, prefix="/api/recommendations", tags=["recommendations"])


@app.on_event("startup")
async def startup_event():
    """Initialize database connection on startup"""
    try:
        await connect_to_mongo()
        print("✅ Backend server ready at http://localhost:8000")
    except Exception as e:
        print(f"❌ Failed to connect to MongoDB: {e}")
        raise


@app.on_event("shutdown")
async def shutdown_event():
    """Close database connection on shutdown"""
    await close_mongo_connection()


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Tourist Plan Guide API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

