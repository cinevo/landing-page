"""
Production configuration management
"""

import os
from functools import lru_cache
from pydantic_settings import BaseSettings
from typing import Dict, List

class Settings(BaseSettings):
    """Application settings with environment variable support"""
    
    # API Keys - NEVER hardcode in production
    openai_api_key: str
    shotstack_api_key: str
    
    # Shotstack Configuration
    shotstack_env: str = "stage"  # or "v1" for production
    
    # Video Settings
    video_duration: int = 90
    request_timeout: int = 30
    max_retries: int = 3
    
    # Audio Settings
    voiceover_volume: float = 0.95
    music_volume: float = 0.08
    
    # Brand Colors
    brand_colors: Dict[str, str] = {
        "toyota": "#d71920",
        "honda": "#0066cc", 
        "ford": "#003478",
        "bmw": "#0066b2",
        "mercedes": "#00adef",
        "audi": "#bb0a30",
        "nissan": "#c3002f",
        "volkswagen": "#001e50",
        "hyundai": "#002c5f",
        "kia": "#05141f",
        "default": "#1a1a1a"
    }
    
    # Brand Logos - High quality URLs
    brand_logos: Dict[str, str] = {
        "toyota": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e7/Toyota.svg/2560px-Toyota.svg.png",
        "honda": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/76/Honda_logo.svg/2048px-Honda_logo.svg.png",
        "ford": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Ford_logo_flat.svg/2048px-Ford_logo_flat.svg.png",
        "bmw": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/44/BMW.svg/2048px-BMW.svg.png",
        "mercedes": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/90/Mercedes-Logo.svg/2048px-Mercedes-Logo.svg.png",
        "default": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e7/Toyota.svg/2560px-Toyota.svg.png"
    }
    
    # Shotstack Transitions
    valid_transitions: List[str] = [
        "fade", "slideLeft", "slideRight", "slideUp", "slideDown",
        "carouselLeft", "carouselRight", "carouselUp", "carouselDown",
        "wipeLeft", "wipeRight", "zoom"
    ]
    
    # Motion Effects
    motion_effects: List[str] = [
        "zoomIn", "zoomOut", "slideLeft", "slideRight", "slideUp", "slideDown"
    ]
    
    # Logging
    log_level: str = "INFO"
    
    # Development
    debug: bool = False
    
    class Config:
        env_file = ".env"
        case_sensitive = False

@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance"""
    return Settings()
