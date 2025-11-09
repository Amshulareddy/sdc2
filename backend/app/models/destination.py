from pydantic import BaseModel
from typing import Optional, List
from bson import ObjectId


class Location(BaseModel):
    latitude: float
    longitude: float
    address: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None


class Review(BaseModel):
    user_id: str
    rating: int  # 1-5
    comment: Optional[str] = None
    created_at: Optional[str] = None


class DestinationBase(BaseModel):
    name: str
    description: Optional[str] = None
    location: Location
    category: Optional[str] = None  # "historical", "natural", "cultural", etc.
    best_time_to_visit: Optional[str] = None
    entry_fee: Optional[float] = None
    opening_hours: Optional[str] = None
    images: Optional[List[str]] = []
    tags: Optional[List[str]] = []


class DestinationCreate(DestinationBase):
    pass


class DestinationUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    location: Optional[Location] = None
    category: Optional[str] = None
    best_time_to_visit: Optional[str] = None
    entry_fee: Optional[float] = None
    opening_hours: Optional[str] = None
    images: Optional[List[str]] = None
    tags: Optional[List[str]] = None


class DestinationResponse(DestinationBase):
    id: str
    reviews: Optional[List[Review]] = []
    average_rating: Optional[float] = None

    class Config:
        from_attributes = True
        json_encoders = {ObjectId: str}

