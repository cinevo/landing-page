"""
Enhanced content analyzer for vehicle listings
"""

import asyncio
import logging
import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from typing import List

from src.core.config import Settings
from src.core.exceptions import ContentAnalysisError
from src.models.vehicle import VehicleData

logger = logging.getLogger("cinevo.content_analyzer")

class ContentAnalyzer:
    """Professional content analyzer with accurate data extraction"""
    
    def __init__(self, settings: Settings):
        self.settings = settings
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        })
    
    async def analyze_listing(self, listing_url: str) -> VehicleData:
        """Extract comprehensive vehicle and dealer data"""
        logger.info(f"🔍 Analyzing listing: {listing_url}")
        
        try:
            response = self.session.get(listing_url, timeout=self.settings.request_timeout)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extract vehicle information
            vehicle_info = self._extract_vehicle_info(soup)
            
            # Extract dealer information
            dealer_info = self._extract_dealer_info(soup, listing_url)
            
            # Extract pricing
            pricing_info = self._extract_pricing(soup)
            
            # Extract features
            features = self._extract_features(soup)
            
            # Extract images
            images = await self._extract_images(soup, listing_url)
            
            # Combine all data
            vehicle_data = VehicleData(
                **vehicle_info,
                **dealer_info,
                **pricing_info,
                features=features,
                images=images
            )
            
            logger.info(f"✅ Extracted data for: {vehicle_data.get_display_name()}")
            return vehicle_data
            
        except Exception as e:
            logger.error(f"Content analysis failed: {e}")
            raise ContentAnalysisError(f"Failed to analyze listing: {e}")
    
    def _extract_vehicle_info(self, soup: BeautifulSoup) -> dict:
        """Extract vehicle year, make, model"""
        data = {}
        
        # Get title and extract vehicle details
        title_sources = [
            soup.find('title'),
            soup.find('h1'),
            soup.select_one('.vehicle-title'),
            soup.select_one('.listing-title')
        ]
        
        title_text = ""
        for source in title_sources:
            if source:
                title_text = source.get_text().strip()
                break
        
        if title_text:
            # Extract year
            year_match = re.search(r'(19|20)\d{2}', title_text)
            if year_match:
                data['year'] = year_match.group()
            
            # Extract make
            makes = [
                'toyota', 'honda', 'ford', 'bmw', 'mercedes', 'audi', 'nissan',
                'volkswagen', 'hyundai', 'kia', 'mazda', 'subaru', 'chevrolet',
                'dodge', 'jeep', 'ram', 'gmc', 'cadillac', 'lincoln', 'acura',
                'infiniti', 'lexus', 'volvo', 'jaguar', 'land rover', 'porsche'
            ]
            
            for make in makes:
                if make.lower() in title_text.lower():
                    data['make'] = make.capitalize()
                    break
            
            # Extract model
            if 'make' in data:
                make_pattern = rf"{data['make'].lower()}\s+(\w+(?:\s+\w+)?)"
                model_match = re.search(make_pattern, title_text.lower())
                if model_match:
                    data['model'] = model_match.group(1).title()
        
        return data
    
    def _extract_dealer_info(self, soup: BeautifulSoup, listing_url: str) -> dict:
        """Extract dealer information"""
        data = {}
        
        # Get dealer from URL and page content
        domain = urlparse(listing_url).netloc
        
        if 'toyota' in domain.lower():
            if 'chatswood' in domain.lower():
                data['dealer_name'] = 'Chatswood Toyota'
                data['dealer_brand'] = 'Toyota'
                data['dealer_location'] = 'Chatswood'
            else:
                data['dealer_name'] = 'Toyota Dealer'
                data['dealer_brand'] = 'Toyota'
                data['dealer_location'] = 'Sydney'
        
        # Extract phone number
        page_text = soup.get_text()
        phone_patterns = [
            r'($$02$$\s*\d{4}\s*\d{4})',
            r'(02\s*\d{4}\s*\d{4})',
        ]
        
        for pattern in phone_patterns:
            match = re.search(pattern, page_text, re.IGNORECASE)
            if match:
                data['dealer_phone'] = match.group(1)
                break
        
        return data
    
    def _extract_pricing(self, soup: BeautifulSoup) -> dict:
        """Extract pricing information"""
        data = {}
        
        price_selectors = [
            '.price', '.vehicle-price', '.listing-price', '.cost',
            '.price-display', '.current-price', '.sale-price',
            '[data-price]', '.price-value', '.amount'
        ]
        
        for selector in price_selectors:
            price_elem = soup.select_one(selector)
            if price_elem:
                price_text = price_elem.get_text()
                price_patterns = [
                    r'\$(\d{1,3}(?:,\d{3})*)',
                    r'AUD[\s$]*(\d{1,3}(?:,\d{3})*)',
                ]
                
                for pattern in price_patterns:
                    price_match = re.search(pattern, price_text, re.IGNORECASE)
                    if price_match:
                        price_value = price_match.group(1)
                        data['price'] = f"${price_value}"
                        break
                
                if 'price' in data:
                    break
        
        return data
    
    def _extract_features(self, soup: BeautifulSoup) -> List[str]:
        """Extract vehicle features"""
        features = []
        
        feature_selectors = [
            '.features li', '.specifications li', '.vehicle-features li',
            '.equipment-list li', '.standard-features li', '.options li',
            '.specs li', '.highlights li', '.key-features li'
        ]
        
        for selector in feature_selectors:
            feature_elems = soup.select(selector)
            for elem in feature_elems:
                feature_text = elem.get_text().strip()
                if feature_text and len(feature_text) > 3:
                    features.append(feature_text)
        
        # Remove duplicates and limit
        unique_features = list(dict.fromkeys(features))
        return unique_features[:10]
    
    async def _extract_images(self, soup: BeautifulSoup, listing_url: str) -> List[str]:
        """Extract high-quality vehicle images"""
        images = []
        
        image_selectors = [
            'img[src*="vehicle"]', 'img[src*="car"]', 'img[src*="auto"]',
            '.vehicle-images img', '.car-images img', '.gallery img',
            '.slider img', '.carousel img', '.photos img'
        ]
        
        for selector in image_selectors:
            img_elems = soup.select(selector)
            for img in img_elems:
                src = img.get('src') or img.get('data-src') or img.get('data-lazy-src')
                if src and self._is_vehicle_image(src):
                    if src.startswith('/'):
                        src = urljoin(listing_url, src)
                    images.append(src)
        
        # Remove duplicates and validate
        unique_images = list(dict.fromkeys(images))
        validated_images = []
        
        for img_url in unique_images:
            if self._validate_image(img_url):
                validated_images.append(img_url)
        
        # Add fallback images if needed
        if len(validated_images) < 6:
            fallback_images = [
                "https://shotstack-assets.s3-ap-southeast-2.amazonaws.com/templates/car-dealer-slideshow/pexels-photo-9513395.jpg",
                "https://shotstack-assets.s3-ap-southeast-2.amazonaws.com/templates/car-dealer-slideshow/pexels-photo-9513355.jpg",
                "https://shotstack-assets.s3-ap-southeast-2.amazonaws.com/templates/car-dealer-slideshow/pexels-photo-9513356.jpg",
                "https://shotstack-assets.s3-ap-southeast-2.amazonaws.com/templates/car-dealer-slideshow/pexels-photo-9513392.jpg",
                "https://shotstack-assets.s3-ap-southeast-2.amazonaws.com/templates/car-dealer-slideshow/pexels-photo-9513393.jpg",
                "https://shotstack-assets.s3-ap-southeast-2.amazonaws.com/templates/car-dealer-slideshow/pexels-photo-9513394.jpg"
            ]
            validated_images.extend(fallback_images)
        
        return validated_images[:8]
    
    def _is_vehicle_image(self, img_url: str) -> bool:
        """Check if image is likely a vehicle image"""
        img_lower = img_url.lower()
        
        exclude_terms = [
            'logo', 'icon', 'nav', 'header', 'footer', 'menu', 'banner',
            'avatar', 'profile', 'thumb', 'thumbnail', 'badge', 'social'
        ]
        if any(term in img_lower for term in exclude_terms):
            return False
        
        include_terms = [
            'car', 'vehicle', 'auto', 'dealerstock', 'large', 'gallery',
            'photo', 'image', 'shot', 'view', 'angle', 'exterior', 'interior'
        ]
        
        return any(term in img_lower for term in include_terms)
    
    def _validate_image(self, url: str) -> bool:
        """Validate image accessibility"""
        try:
            response = self.session.head(url, timeout=5)
            if response.status_code == 200:
                content_type = response.headers.get('content-type', '')
                return 'image' in content_type.lower()
            return False
        except:
            return False
