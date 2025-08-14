#!/usr/bin/env python3
"""
CINEVO - Production-Ready AI Automotive Video Platform
Professional Australian automotive commercials in under 5 minutes
"""

import asyncio
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, HttpUrl
from typing import Optional, List, Dict, Any
import uvicorn

from src.core.config import get_settings
from src.core.logging import setup_logging
from src.services.cinevo_service import CinevoService
from src.models.requests import VideoCreationRequest, VideoCreationResponse
from src.core.exceptions import CinevoException

# Setup logging
setup_logging()
logger = logging.getLogger("cinevo.main")

# Global service instance
cinevo_service: Optional[CinevoService] = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan management"""
    global cinevo_service
    
    # Startup
    logger.info("🚀 Starting Cinevo Production System")
    settings = get_settings()
    cinevo_service = CinevoService(settings)
    
    yield
    
    # Shutdown
    logger.info("🛑 Shutting down Cinevo Production System")
    if cinevo_service:
        await cinevo_service.cleanup()

# Create FastAPI app
app = FastAPI(
    title="Cinevo - AI Automotive Video Platform",
    description="Professional Australian automotive commercials in under 5 minutes",
    version="2.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "service": "Cinevo AI Automotive Video Platform",
        "version": "2.0.0",
        "status": "operational",
        "description": "Professional Australian automotive commercials in under 5 minutes"
    }

@app.get("/health")
async def health_check():
    """Detailed health check"""
    if not cinevo_service:
        raise HTTPException(status_code=503, detail="Service not initialized")
    
    health_status = await cinevo_service.health_check()
    return health_status

@app.post("/api/v1/create-video", response_model=VideoCreationResponse)
async def create_video(
    request: VideoCreationRequest,
    background_tasks: BackgroundTasks
):
    """Create a professional automotive commercial"""
    if not cinevo_service:
        raise HTTPException(status_code=503, detail="Service not initialized")
    
    try:
        logger.info(f"🎬 Creating video for: {request.listing_url}")
        
        # Create video
        result = await cinevo_service.create_commercial(
            listing_url=str(request.listing_url),
            manual_data=request.manual_data
        )
        
        return VideoCreationResponse(**result)
        
    except CinevoException as e:
        logger.error(f"Cinevo error: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/api/v1/video/{video_id}")
async def get_video_status(video_id: str):
    """Get video creation status"""
    if not cinevo_service:
        raise HTTPException(status_code=503, detail="Service not initialized")
    
    try:
        status = await cinevo_service.get_video_status(video_id)
        if not status:
            raise HTTPException(status_code=404, detail="Video not found")
        return status
    except Exception as e:
        logger.error(f"Error getting video status: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

if __name__ == "__main__":
    # For development - run with: python main.py
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
