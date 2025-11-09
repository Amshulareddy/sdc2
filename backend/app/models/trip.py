from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from bson import ObjectId


class Location(BaseModel):
    latitude: float
    longitude: float
    address: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None


class Activity(BaseModel):
    name: str
    description: Optional[str] = None
    location: Location
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    cost: Optional[float] = None
    category: Optional[str] = None  # "sightseeing", "restaurant", "accommodation", etc.


class TripBase(BaseModel):
    title: str
    description: Optional[str] = None
    destination: str
    start_date: datetime
    end_date: datetime
    budget: Optional[float] = None
    activities: Optional[List[Activity]] = []


class TripCreate(TripBase):
    # user_id is added by the backend, not required from frontend
    pass


class TripUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    destination: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    budget: Optional[float] = None
    activities: Optional[List[Activity]] = None


class TripResponse(TripBase):
    id: str
    user_id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        json_encoders = {ObjectId: str}

