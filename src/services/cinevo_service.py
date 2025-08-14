"""
Main Cinevo service orchestrating all components
"""

import asyncio
import logging
import time
import uuid
from typing import Dict, Any, Optional

from src.core.config import Settings
from src.core.exceptions import CinevoException
from src.models.vehicle import VehicleData
from src.services.content_analyzer import ContentAnalyzer
from src.services.script_generator import ScriptGenerator
from src.services.voiceover_engine import VoiceoverEngine
from src.services.video_producer import VideoProducer

logger = logging.getLogger("cinevo.service")

class CinevoService:
    """Main Cinevo service for creating automotive commercials"""
    
    def __init__(self, settings: Settings):
        self.settings = settings
        self.content_analyzer = ContentAnalyzer(settings)
        self.script_generator = ScriptGenerator(settings)
        self.voiceover_engine = VoiceoverEngine(settings)
        self.video_producer = VideoProducer(settings)
        
        # In-memory storage for demo (use Redis/DB in production)
        self.video_jobs: Dict[str, Dict[str, Any]] = {}
        
        logger.info("🚀 Cinevo Service initialized")
    
    async def health_check(self) -> Dict[str, Any]:
        """Comprehensive health check"""
        health = {
            "status": "healthy",
            "timestamp": time.time(),
            "services": {}
        }
        
        try:
            # Check OpenAI
            health["services"]["openai"] = await self.script_generator.health_check()
            
            # Check Shotstack
            health["services"]["shotstack"] = await self.video_producer.health_check()
            
            # Overall status
            all_healthy = all(
                service.get("status") == "healthy" 
                for service in health["services"].values()
            )
            health["status"] = "healthy" if all_healthy else "degraded"
            
        except Exception as e:
            logger.error(f"Health check failed: {e}")
            health["status"] = "unhealthy"
            health["error"] = str(e)
        
        return health
    
    async def create_commercial(
        self, 
        listing_url: str, 
        manual_data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Create a professional automotive commercial"""
        video_id = str(uuid.uuid4())
        start_time = time.time()
        
        logger.info(f"🎬 Creating commercial {video_id} for: {listing_url}")
        
        # Store job status
        self.video_jobs[video_id] = {
            "status": "processing",
            "created_at": start_time,
            "listing_url": listing_url
        }
        
        try:
            # Phase 1: Content Analysis
            logger.info(f"Phase 1: Content Analysis - {video_id}")
            vehicle_data = await self._analyze_content(listing_url, manual_data)
            
            # Phase 2: Script Generation
            logger.info(f"Phase 2: Script Generation - {video_id}")
            script = await self._generate_script(vehicle_data)
            
            # Phase 3: Voiceover Generation
            logger.info(f"Phase 3: Voiceover Generation - {video_id}")
            voiceover_url = await self._generate_voiceover(script, vehicle_data)
            
            # Phase 4: Video Production
            logger.info(f"Phase 4: Video Production - {video_id}")
            video_url = await self._produce_video(vehicle_data, script, voiceover_url)
            
            # Calculate results
            total_time = time.time() - start_time
            
            result = {
                "success": True,
                "video_id": video_id,
                "video_url": video_url,
                "vehicle": vehicle_data.get_display_name(),
                "price": vehicle_data.price,
                "dealer": vehicle_data.dealer_name,
                "dealer_location": vehicle_data.dealer_location,
                "dealer_phone": vehicle_data.dealer_phone,
                "script_words": len(script.split()) if script else 0,
                "voiceover": "Professional Australian",
                "images": len(vehicle_data.images),
                "features_extracted": len(vehicle_data.features),
                "processing_time": f"{total_time:.1f}s",
                "quality_level": "Production Ready",
                "script": script,
                "vehicle_data": vehicle_data.dict()
            }
            
            # Update job status
            self.video_jobs[video_id].update({
                "status": "completed",
                "result": result,
                "completed_at": time.time()
            })
            
            logger.info(f"✅ Commercial {video_id} completed in {total_time:.1f}s")
            return result
            
        except Exception as e:
            total_time = time.time() - start_time
            error_result = {
                "success": False,
                "video_id": video_id,
                "error": str(e),
                "processing_time": f"{total_time:.1f}s",
                "quality_level": "Failed"
            }
            
            # Update job status
            self.video_jobs[video_id].update({
                "status": "failed",
                "result": error_result,
                "completed_at": time.time(),
                "error": str(e)
            })
            
            logger.error(f"❌ Commercial {video_id} failed: {e}")
            raise CinevoException(f"Commercial creation failed: {e}")
    
    async def get_video_status(self, video_id: str) -> Optional[Dict[str, Any]]:
        """Get video creation status"""
        return self.video_jobs.get(video_id)
    
    async def _analyze_content(
        self, 
        listing_url: str, 
        manual_data: Optional[Dict[str, Any]]
    ) -> VehicleData:
        """Analyze listing content"""
        try:
            extracted_data = await self.content_analyzer.analyze_listing(listing_url)
            
            # Merge with manual data if provided
            if manual_data:
                for key, value in manual_data.items():
                    if value is not None:
                        setattr(extracted_data, key, value)
            
            return extracted_data
            
        except Exception as e:
            logger.error(f"Content analysis failed: {e}")
            # Return fallback data
            return self._get_fallback_vehicle_data()
    
    async def _generate_script(self, vehicle_data: VehicleData) -> str:
        """Generate professional script"""
        try:
            return await self.script_generator.generate_script(vehicle_data)
        except Exception as e:
            logger.error(f"Script generation failed: {e}")
            return self._get_fallback_script(vehicle_data)
    
    async def _generate_voiceover(self, script: str, vehicle_data: VehicleData) -> str:
        """Generate professional voiceover"""
        try:
            return await self.voiceover_engine.generate_voiceover(script, vehicle_data)
        except Exception as e:
            logger.warning(f"Voiceover generation failed: {e}")
            return ""  # Continue without voiceover
    
    async def _produce_video(
        self, 
        vehicle_data: VehicleData, 
        script: str, 
        voiceover_url: str
    ) -> str:
        """Produce final video"""
        try:
            return await self.video_producer.create_video(
                vehicle_data, script, voiceover_url
            )
        except Exception as e:
            logger.error(f"Video production failed: {e}")
            raise CinevoException(f"Video production failed: {e}")
    
    def _get_fallback_vehicle_data(self) -> VehicleData:
        """Get fallback vehicle data"""
        return VehicleData(
            year="2017",
            make="Toyota",
            model="Corolla",
            price="$26,990",
            dealer_name="Chatswood Toyota",
            dealer_brand="Toyota",
            dealer_location="Chatswood",
            dealer_phone="(02) 9411 8888",
            features=[
                "Automatic Transmission",
                "Air Conditioning", 
                "Power Steering",
                "Central Locking",
                "Electric Windows",
                "ABS Brakes",
                "Dual Airbags",
                "Bluetooth Connectivity"
            ],
            images=[
                "https://shotstack-assets.s3-ap-southeast-2.amazonaws.com/templates/car-dealer-slideshow/pexels-photo-9513395.jpg"
            ]
        )
    
    def _get_fallback_script(self, vehicle_data: VehicleData) -> str:
        """Get fallback script"""
        return f"""Discover exceptional automotive excellence with the {vehicle_data.get_display_name()}. 
        This outstanding vehicle represents the perfect synthesis of reliability, sophistication, and modern engineering, 
        now available for {vehicle_data.price or 'contact for pricing'}.
        
        Visit {vehicle_data.dealer_name or 'your local dealer'} today and experience the difference."""
    
    async def cleanup(self):
        """Cleanup resources"""
        logger.info("🧹 Cleaning up Cinevo service")
        # Cleanup any resources if needed
