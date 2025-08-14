"""
Request and response models
"""

from pydantic import BaseModel, HttpUrl
from typing import Optional, List, Dict, Any

class ManualVehicleData(BaseModel):
    """Manual vehicle data override"""
    year: Optional[str] = None
    make: Optional[str] = None
    model: Optional[str] = None
    price: Optional[str] = None
    dealer_name: Optional[str] = None
    dealer_location: Optional[str] = None
    dealer_phone: Optional[str] = None
    features: Optional[List[str]] = None

class VideoCreationRequest(BaseModel):
    """Request to create a video"""
    listing_url: HttpUrl
    manual_data: Optional[ManualVehicleData] = None

class VideoCreationResponse(BaseModel):
    """Response from video creation"""
    success: bool
    video_url: Optional[str] = None
    video_id: Optional[str] = None
    vehicle: Optional[str] = None
    price: Optional[str] = None
    dealer: Optional[str] = None
    dealer_location: Optional[str] = None
    dealer_phone: Optional[str] = None
    script_words: Optional[int] = None
    voiceover: Optional[str] = None
    images: Optional[int] = None
    features_extracted: Optional[int] = None
    processing_time: Optional[str] = None
    quality_level: Optional[str] = None
    error: Optional[str] = None
    script: Optional[str] = None
    vehicle_data: Optional[Dict[str, Any]] = None
