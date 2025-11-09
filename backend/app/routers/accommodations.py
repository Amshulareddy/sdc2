from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from bson import ObjectId
from pydantic import BaseModel

from app.database import get_database

router = APIRouter()


class Location(BaseModel):
    latitude: float
    longitude: float
    address: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None


class AccommodationBase(BaseModel):
    name: str
    description: Optional[str] = None
    location: Location
    type: Optional[str] = None  # "hotel", "hostel", "resort", "apartment", etc.
    price_per_night: Optional[float] = None
    rating: Optional[float] = None
    amenities: Optional[List[str]] = []
    booking_link: Optional[str] = None
    images: Optional[List[str]] = []


class AccommodationCreate(AccommodationBase):
    pass


class AccommodationResponse(AccommodationBase):
    id: str

    class Config:
        from_attributes = True
        json_encoders = {ObjectId: str}


@router.post("/", response_model=AccommodationResponse, status_code=201)
async def create_accommodation(accommodation: AccommodationCreate):
    """Create a new accommodation"""
    db = get_database()
    
    accommodation_dict = accommodation.dict()
    result = await db.accommodations.insert_one(accommodation_dict)
    accommodation_dict["id"] = str(result.inserted_id)
    
    return AccommodationResponse(**accommodation_dict)


@router.get("/", response_model=List[AccommodationResponse])
async def get_accommodations(
    city: Optional[str] = Query(None),
    type: Optional[str] = Query(None),
    max_price: Optional[float] = Query(None),
    limit: int = Query(50, le=100)
):
    """Get accommodations with optional filters"""
    db = get_database()
    
    query = {}
    if city:
        query["location.city"] = {"$regex": city, "$options": "i"}
    if type:
        query["type"] = type
    if max_price:
        query["price_per_night"] = {"$lte": max_price}
    
    accommodations = await db.accommodations.find(query).limit(limit).to_list(length=limit)
    
    for acc in accommodations:
        acc["id"] = str(acc.pop("_id"))
    
    return [AccommodationResponse(**acc) for acc in accommodations]


@router.get("/{accommodation_id}", response_model=AccommodationResponse)
async def get_accommodation(accommodation_id: str):
    """Get a specific accommodation by ID"""
    db = get_database()
    
    if not ObjectId.is_valid(accommodation_id):
        raise HTTPException(status_code=400, detail="Invalid accommodation ID")
    
    accommodation = await db.accommodations.find_one({"_id": ObjectId(accommodation_id)})
    
    if not accommodation:
        raise HTTPException(status_code=404, detail="Accommodation not found")
    
    accommodation["id"] = str(accommodation.pop("_id"))
    return AccommodationResponse(**accommodation)

