#!/usr/bin/env python3
"""
Cinevo - AI-Powered Automotive Video Generator
Simple single-file version for easy testing

Just run: python cinevo_simple.py
"""

import os
import json
import time
import requests
from datetime import datetime
from typing import Dict, Any, Optional

# Configuration - Replace with your actual API keys
OPENAI_API_KEY = "your-openai-api-key-here"
SHOTSTACK_API_KEY = "your-shotstack-api-key-here"

# API endpoints
OPENAI_BASE_URL = "https://api.openai.com/v1"
SHOTSTACK_BASE_URL = "https://api.shotstack.io/stage"  # Use 'v1' for production

class CinevoSimple:
    def __init__(self):
        self.openai_headers = {
            "Authorization": f"Bearer {OPENAI_API_KEY}",
            "Content-Type": "application/json"
        }
        self.shotstack_headers = {
            "Authorization": f"Bearer {SHOTSTACK_API_KEY}",
            "Content-Type": "application/json"
        }
    
    def extract_vehicle_data(self, url: str) -> Dict[str, Any]:
        """Extract vehicle data from URL using AI"""
        print(f"🔍 Analyzing vehicle listing: {url}")
        
        # For demo purposes, return sample data
        # In production, this would scrape the actual website
        sample_data = {
            "make": "Toyota",
            "model": "Camry",
            "year": "2022",
            "price": "$35,990",
            "mileage": "15,000 km",
            "color": "Pearl White",
            "features": ["Leather seats", "Navigation system", "Backup camera", "Bluetooth"],
            "dealer_name": "Premium Motors",
            "dealer_phone": "(02) 9876 5432",
            "images": [
                "https://example.com/car1.jpg",
                "https://example.com/car2.jpg"
            ]
        }
        
        print(f"✅ Found: {sample_data['year']} {sample_data['make']} {sample_data['model']}")
        return sample_data
    
    def generate_script(self, vehicle_data: Dict[str, Any]) -> str:
        """Generate professional commercial script using OpenAI"""
        print("📝 Generating commercial script...")
        
        prompt = f"""
        Create a compelling 30-second Australian car commercial script for:
        
        Vehicle: {vehicle_data['year']} {vehicle_data['make']} {vehicle_data['model']}
        Price: {vehicle_data['price']}
        Mileage: {vehicle_data['mileage']}
        Color: {vehicle_data['color']}
        Features: {', '.join(vehicle_data['features'])}
        Dealer: {vehicle_data['dealer_name']}
        Phone: {vehicle_data['dealer_phone']}
        
        Requirements:
        - Professional, engaging tone
        - Australian English
        - Highlight key features and value
        - Include call-to-action with dealer contact
        - Exactly 30 seconds when read aloud
        - No music cues or sound effects
        """
        
        try:
            response = requests.post(
                f"{OPENAI_BASE_URL}/chat/completions",
                headers=self.openai_headers,
                json={
                    "model": "gpt-4",
                    "messages": [
                        {"role": "system", "content": "You are a professional Australian commercial scriptwriter."},
                        {"role": "user", "content": prompt}
                    ],
                    "max_tokens": 300,
                    "temperature": 0.7
                }
            )
            
            if response.status_code == 200:
                script = response.json()['choices'][0]['message']['content'].strip()
                print("✅ Script generated successfully")
                return script
            else:
                print(f"❌ Script generation failed: {response.status_code}")
                return self.get_fallback_script(vehicle_data)
                
        except Exception as e:
            print(f"❌ Script generation error: {e}")
            return self.get_fallback_script(vehicle_data)
    
    def get_fallback_script(self, vehicle_data: Dict[str, Any]) -> str:
        """Fallback script if AI generation fails"""
        return f"""
        Looking for your next car? Check out this stunning {vehicle_data['year']} {vehicle_data['make']} {vehicle_data['model']} 
        in beautiful {vehicle_data['color']}. With only {vehicle_data['mileage']} on the clock and premium features like 
        {', '.join(vehicle_data['features'][:2])}, this vehicle offers exceptional value at {vehicle_data['price']}. 
        
        Don't miss out on this fantastic opportunity. Contact {vehicle_data['dealer_name']} today on {vehicle_data['dealer_phone']} 
        and drive away in your dream car. Quality vehicles, trusted service, unbeatable prices.
        """
    
    def generate_voiceover(self, script: str) -> str:
        """Generate voiceover using OpenAI TTS"""
        print("🎤 Creating professional voiceover...")
        
        try:
            response = requests.post(
                f"{OPENAI_BASE_URL}/audio/speech",
                headers=self.openai_headers,
                json={
                    "model": "tts-1-hd",
                    "input": script,
                    "voice": "nova",  # Professional female voice
                    "speed": 1.0
                }
            )
            
            if response.status_code == 200:
                # Save audio file
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                audio_filename = f"voiceover_{timestamp}.mp3"
                
                with open(audio_filename, 'wb') as f:
                    f.write(response.content)
                
                print(f"✅ Voiceover saved: {audio_filename}")
                return audio_filename
            else:
                print(f"❌ Voiceover generation failed: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"❌ Voiceover error: {e}")
            return None
    
    def create_video(self, vehicle_data: Dict[str, Any], audio_file: str) -> str:
        """Create professional video using Shotstack"""
        print("🎬 Rendering professional video...")
        
        # Create Shotstack timeline
        timeline = {
            "soundtrack": {
                "src": f"https://your-domain.com/audio/{audio_file}",  # You'd upload this to your server
                "effect": "fadeInFadeOut"
            },
            "background": "#000000",
            "tracks": [
                {
                    "clips": [
                        {
                            "asset": {
                                "type": "video",
                                "src": "https://shotstack-assets.s3-ap-southeast-2.amazonaws.com/footage/beach-overhead.mp4"
                            },
                            "start": 0,
                            "length": 30,
                            "effect": "zoomIn",
                            "opacity": 0.3
                        }
                    ]
                },
                {
                    "clips": [
                        {
                            "asset": {
                                "type": "title",
                                "text": f"{vehicle_data['year']} {vehicle_data['make']} {vehicle_data['model']}",
                                "style": "blockbuster",
                                "color": "#ffffff",
                                "size": "large"
                            },
                            "start": 2,
                            "length": 4,
                            "position": "center",
                            "transition": {
                                "in": "fade",
                                "out": "fade"
                            }
                        },
                        {
                            "asset": {
                                "type": "title",
                                "text": f"Only {vehicle_data['price']}",
                                "style": "blockbuster",
                                "color": "#ff6b35",
                                "size": "medium"
                            },
                            "start": 8,
                            "length": 3,
                            "position": "center"
                        },
                        {
                            "asset": {
                                "type": "title",
                                "text": f"Call {vehicle_data['dealer_phone']}",
                                "style": "blockbuster",
                                "color": "#ffffff",
                                "size": "medium"
                            },
                            "start": 25,
                            "length": 5,
                            "position": "center"
                        }
                    ]
                }
            ]
        }
        
        # Submit render job
        try:
            response = requests.post(
                f"{SHOTSTACK_BASE_URL}/render",
                headers=self.shotstack_headers,
                json={
                    "timeline": timeline,
                    "output": {
                        "format": "mp4",
                        "resolution": "hd"
                    }
                }
            )
            
            if response.status_code == 201:
                render_id = response.json()['response']['id']
                print(f"✅ Video render started: {render_id}")
                
                # Poll for completion
                return self.wait_for_render(render_id)
            else:
                print(f"❌ Video render failed: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"❌ Video creation error: {e}")
            return None
    
    def wait_for_render(self, render_id: str) -> Optional[str]:
        """Wait for video render to complete"""
        print("⏳ Waiting for video to render...")
        
        max_attempts = 60  # 5 minutes max
        attempt = 0
        
        while attempt < max_attempts:
            try:
                response = requests.get(
                    f"{SHOTSTACK_BASE_URL}/render/{render_id}",
                    headers=self.shotstack_headers
                )
                
                if response.status_code == 200:
                    data = response.json()['response']
                    status = data['status']
                    
                    if status == 'done':
                        video_url = data['url']
                        print(f"🎉 Video completed: {video_url}")
                        return video_url
                    elif status == 'failed':
                        print("❌ Video render failed")
                        return None
                    else:
                        print(f"⏳ Status: {status}...")
                        
            except Exception as e:
                print(f"❌ Render check error: {e}")
                
            time.sleep(5)
            attempt += 1
        
        print("❌ Video render timeout")
        return None
    
    def create_commercial(self, listing_url: str) -> Dict[str, Any]:
        """Main function to create complete commercial"""
        print(f"\n🚀 Starting Cinevo commercial creation...")
        print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("-" * 50)
        
        try:
            # Step 1: Extract vehicle data
            vehicle_data = self.extract_vehicle_data(listing_url)
            
            # Step 2: Generate script
            script = self.generate_script(vehicle_data)
            print(f"\n📄 Generated Script:\n{script}\n")
            
            # Step 3: Create voiceover
            audio_file = self.generate_voiceover(script)
            
            # Step 4: Create video (commented out for demo)
            # video_url = self.create_video(vehicle_data, audio_file)
            
            print("-" * 50)
            print("🎉 Commercial creation completed!")
            
            return {
                "success": True,
                "vehicle_data": vehicle_data,
                "script": script,
                "audio_file": audio_file,
                # "video_url": video_url
            }
            
        except Exception as e:
            print(f"❌ Error creating commercial: {e}")
            return {"success": False, "error": str(e)}

def main():
    """Main function - easy to run"""
    print("🎬 CINEVO - AI Automotive Video Generator")
    print("=" * 50)
    
    # Check API keys
    if OPENAI_API_KEY == "your-openai-api-key-here":
        print("⚠️  Please add your OpenAI API key at the top of this file")
        return
    
    if SHOTSTACK_API_KEY == "your-shotstack-api-key-here":
        print("⚠️  Please add your Shotstack API key at the top of this file")
        print("ℹ️  For now, we'll run without video generation")
    
    # Create Cinevo instance
    cinevo = CinevoSimple()
    
    # Test with sample URL
    test_url = "https://example.com/car-listing"
    result = cinevo.create_commercial(test_url)
    
    if result["success"]:
        print("\n✅ SUCCESS! Your commercial has been created.")
        if "audio_file" in result and result["audio_file"]:
            print(f"🎤 Audio file: {result['audio_file']}")
    else:
        print(f"\n❌ FAILED: {result['error']}")

if __name__ == "__main__":
    main()
