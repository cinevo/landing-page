"""
Vehicle data models
"""

from pydantic import BaseModel
from typing import Optional, List

class VehicleData(BaseModel):
    """Complete vehicle information"""
    year: Optional[str] = None
    make: Optional[str] = None
    model: Optional[str] = None
    price: Optional[str] = None
    dealer_name: Optional[str] = None
    dealer_brand: Optional[str] = None
    dealer_location: Optional[str] = None
    dealer_phone: Optional[str] = None
    features: List[str] = []
    images: List[str] = []
    
    def get_display_name(self) -> str:
        """Get formatted vehicle display name"""
        parts = [self.year, self.make, self.model]
        return " ".join(filter(None, parts))
    
    def get_brand_key(self) -> str:
        """Get brand key for colors/logos"""
        if self.make:
            return self.make.lower()
        return "default"
