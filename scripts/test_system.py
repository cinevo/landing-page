#!/usr/bin/env python3
"""
Test script for Cinevo system
Run with: python scripts/test_system.py
"""

import asyncio
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.core.config import get_settings
from src.services.cinevo_service import CinevoService

async def test_cinevo():
    """Test the Cinevo system"""
    print("🎬 CINEVO PRODUCTION SYSTEM TEST")
    print("=" * 50)
    
    # Initialize
    settings = get_settings()
    cinevo = CinevoService(settings)
    
    # Health check
    print("🏥 Health Check...")
    health = await cinevo.health_check()
    print(f"Status: {health['status']}")
    
    if health['status'] != 'healthy':
        print("❌ System not healthy, aborting test")
        return
    
    # Test data
    test_url = "https://chatswoodtoyota.com.au/inventory/pre-owned/Toyota/Corolla/Ascent/MR053REH205303760"
    test_data = {
        "year": "2017",
        "make": "Toyota", 
        "model": "Corolla",
        "price": "$26,990",
        "dealer_name": "Chatswood Toyota",
        "dealer_location": "Chatswood",
        "dealer_phone": "(02) 9411 8888",
        "features": [
            "Automatic Transmission",
            "Air Conditioning",
            "Power Steering", 
            "Central Locking",
            "Electric Windows"
        ]
    }
    
    print(f"🎯 Creating commercial for: {test_data['year']} {test_data['make']} {test_data['model']}")
    
    try:
        result = await cinevo.create_commercial(test_url, test_data)
        
        if result['success']:
            print("✅ SUCCESS!")
            print(f"📹 Video URL: {result['video_url']}")
            print(f"⏱️ Processing Time: {result['processing_time']}")
            print(f"📝 Script Words: {result['script_words']}")
            print(f"🖼️ Images: {result['images']}")
        else:
            print("❌ FAILED!")
            print(f"Error: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ EXCEPTION: {e}")
    
    await cinevo.cleanup()

if __name__ == "__main__":
    asyncio.run(test_cinevo())
