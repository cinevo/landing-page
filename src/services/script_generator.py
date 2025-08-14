"""
Professional script generator for Australian automotive commercials
"""

import logging
import openai
import re
from typing import Dict, Any

from src.core.config import Settings
from src.core.exceptions import ScriptGenerationError
from src.models.vehicle import VehicleData

logger = logging.getLogger("cinevo.script_generator")

class ScriptGenerator:
    """Professional Australian script generator"""
    
    def __init__(self, settings: Settings):
        self.settings = settings
        try:
            self.client = openai.OpenAI(api_key=settings.openai_api_key)
            logger.info("🤖 Script generator initialized")
        except Exception as e:
            logger.error(f"OpenAI initialization failed: {e}")
            self.client = None
    
    async def health_check(self) -> Dict[str, Any]:
        """Check OpenAI service health"""
        if not self.client:
            return {"status": "unhealthy", "error": "OpenAI client not initialized"}
        
        try:
            # Simple test call
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": "Hello"}],
                max_tokens=5
            )
            return {"status": "healthy", "model": "gpt-4o-mini"}
        except Exception as e:
            return {"status": "unhealthy", "error": str(e)}
    
    async def generate_script(self, vehicle_data: VehicleData) -> str:
        """Generate sophisticated Australian automotive commercial script"""
        logger.info(f"📝 Generating script for: {vehicle_data.get_display_name()}")
        
        if not self.client:
            return self._get_fallback_script(vehicle_data)
        
        try:
            prompt = self._create_script_prompt(vehicle_data)
            
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system", 
                        "content": self._get_system_prompt()
                    },
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )
            
            script = response.choices[0].message.content.strip()
            script = self._enhance_script(script, vehicle_data)
            
            logger.info(f"✅ Generated {len(script.split())} word script")
            return script
            
        except Exception as e:
            logger.error(f"Script generation failed: {e}")
            raise ScriptGenerationError(f"Failed to generate script: {e}")
    
    def _get_system_prompt(self) -> str:
        """Get system prompt for script generation"""
        return """You are an elite Australian automotive copywriter specializing in luxury car commercials. 
        You write sophisticated scripts that sound premium and professional while maintaining authentic Australian language patterns. 
        Think BMW, Mercedes, Audi level sophistication with Australian authenticity. 
        NEVER use state abbreviations or names in scripts as they sound unnatural in voiceovers."""
    
    def _create_script_prompt(self, vehicle_data: VehicleData) -> str:
        """Create detailed prompt for script generation"""
        vehicle_profile = self._create_vehicle_profile(vehicle_data)
        
        return f"""Create a sophisticated 90-second Australian automotive commercial script for:

{vehicle_profile}

**PROFESSIONAL REQUIREMENTS:**
- Exactly 220-240 words for precise 90-second timing
- Sophisticated Australian automotive commercial style (BMW/Mercedes quality level)
- MUST include accurate pricing: {vehicle_data.price or 'Contact for pricing'}
- Professional Australian pronunciation but premium language
- Strong, compelling calls to action with sophistication
- Mention specific vehicle features and premium benefits
- Sound like a luxury automotive commercial with Australian accent

**CRITICAL LOCATION RULE:**
- ONLY use town/city names (like "Chatswood") 
- NEVER use state names (like "NSW", "Victoria", "Queensland")
- This is for natural voiceover pronunciation

**TONE & STYLE:**
- Sophisticated, premium, authoritative Australian voice
- Professional automotive industry language
- Confident without being pushy - luxury car commercial quality
- Emphasize excellence, sophistication, and premium value
- Use terms like "exceptional", "outstanding", "sophisticated", "premium"

**MUST INCLUDE:**
- Accurate price: "{vehicle_data.price or 'Contact for pricing'}"
- Dealer: "{vehicle_data.dealer_name or 'Premium Motors'}"
- Location: "{vehicle_data.dealer_location or 'Your Local Area'}" (town name only, no state)
- Phone: "{vehicle_data.dealer_phone or 'Call today'}"
- Key vehicle features and benefits

**AVOID:**
- Casual phrases like "G'day", "mate", "fair dinkum"
- State names (NSW, VIC, QLD, etc.)
- Overly casual or informal language
- American automotive terminology

Write as sophisticated Australian commercial narrative suitable for premium automotive brands."""
    
    def _create_vehicle_profile(self, vehicle_data: VehicleData) -> str:
        """Create comprehensive vehicle profile"""
        features_text = ', '.join(vehicle_data.features[:6]) if vehicle_data.features else 'Premium features available'
        
        return f"""**VEHICLE DETAILS:**
- Vehicle: {vehicle_data.get_display_name()}
- Price: {vehicle_data.price or 'Contact for pricing'}
- Premium Features: {features_text}

**DEALER INFORMATION:**
- Dealer: {vehicle_data.dealer_name or 'Premium Motors'}
- Location: {vehicle_data.dealer_location or 'Your Area'} (town name only, no state)
- Phone: {vehicle_data.dealer_phone or 'Call today'}"""
    
    def _enhance_script(self, script: str, vehicle_data: VehicleData) -> str:
        """Enhance script with professional touches"""
        # Clean formatting
        script = re.sub(r'\[.*?\]|$$.*?$$', '', script)
        script = re.sub(r'\*\*.*?\*\*', '', script)
        script = re.sub(r'\s+', ' ', script).strip()
        
        # Remove state names for better voiceover
        script = re.sub(r',\s*(NSW|VIC|QLD|SA|WA|TAS|NT|ACT)', '', script, flags=re.IGNORECASE)
        script = re.sub(r'\s+(NSW|VIC|QLD|SA|WA|TAS|NT|ACT)', '', script, flags=re.IGNORECASE)
        
        # Ensure key information is included
        if vehicle_data.price and vehicle_data.price not in script:
            script = script.replace('contact for pricing', vehicle_data.price.lower())
        
        return script
    
    def _get_fallback_script(self, vehicle_data: VehicleData) -> str:
        """Professional fallback script"""
        features_text = ', '.join(vehicle_data.features[:4]) if vehicle_data.features else 'automatic transmission, air conditioning, power steering, and premium safety features'
        
        return f"""Discover exceptional automotive excellence with the {vehicle_data.get_display_name()}. This outstanding vehicle represents the perfect synthesis of reliability, sophistication, and modern engineering, now available for {vehicle_data.price or 'contact for pricing'}.

Featuring {features_text}, this {vehicle_data.model or 'vehicle'} delivers premium comfort and advanced technology for the discerning driver. With {vehicle_data.make or 'manufacturer'}'s renowned build quality and exceptional fuel efficiency, every journey becomes an experience in automotive refinement.

Our comprehensive manufacturer warranty and expert service support ensure your investment in premium motoring is protected for years to come. This represents genuine value in today's market - vehicles of this quality and sophistication are increasingly rare.

Experience the {vehicle_data.get_display_name()} today. This exceptional vehicle won't remain available long at this price. Discover why {vehicle_data.make or 'this brand'} continues to set the standard for automotive excellence.

Visit {vehicle_data.dealer_name or 'your local dealer'} in {vehicle_data.dealer_location or 'your area'}, or call {vehicle_data.dealer_phone or 'today'} to arrange your personal consultation. Our experienced team is ready to assist you in making this outstanding vehicle your own.

{vehicle_data.dealer_name or 'Your dealer'} - where automotive excellence meets exceptional service."""
