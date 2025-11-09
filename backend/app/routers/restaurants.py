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


class RestaurantBase(BaseModel):
    name: str
    description: Optional[str] = None
    location: Location
    cuisine_type: Optional[str] = None
    price_range: Optional[str] = None  # "$", "$$", "$$$", "$$$$"
    rating: Optional[float] = None
    dietary_options: Optional[List[str]] = []  # ["vegetarian", "vegan", "gluten-free", etc.]
    opening_hours: Optional[str] = None
    booking_link: Optional[str] = None
    images: Optional[List[str]] = []


class RestaurantCreate(RestaurantBase):
    pass


class RestaurantResponse(RestaurantBase):
    id: str

    class Config:
        from_attributes = True
        json_encoders = {ObjectId: str}


@router.post("/", response_model=RestaurantResponse, status_code=201)
async def create_restaurant(restaurant: RestaurantCreate):
    """Create a new restaurant"""
    db = get_database()
    
    restaurant_dict = restaurant.dict()
    result = await db.restaurants.insert_one(restaurant_dict)
    restaurant_dict["id"] = str(result.inserted_id)
    
    return RestaurantResponse(**restaurant_dict)


@router.get("/", response_model=List[RestaurantResponse])
async def get_restaurants(
    city: Optional[str] = Query(None),
    cuisine_type: Optional[str] = Query(None),
    price_range: Optional[str] = Query(None),
    dietary_option: Optional[str] = Query(None),
    limit: int = Query(50, le=100)
):
    """Get restaurants with optional filters"""
    db = get_database()
    
    query = {}
    if city:
        query["location.city"] = {"$regex": city, "$options": "i"}
    if cuisine_type:
        query["cuisine_type"] = {"$regex": cuisine_type, "$options": "i"}
    if price_range:
        query["price_range"] = price_range
    if dietary_option:
        query["dietary_options"] = {"$in": [dietary_option]}
    
    restaurants = await db.restaurants.find(query).limit(limit).to_list(length=limit)
    
    for rest in restaurants:
        rest["id"] = str(rest.pop("_id"))
    
    return [RestaurantResponse(**rest) for rest in restaurants]


@router.get("/{restaurant_id}", response_model=RestaurantResponse)
async def get_restaurant(restaurant_id: str):
    """Get a specific restaurant by ID"""
    db = get_database()
    
    if not ObjectId.is_valid(restaurant_id):
        raise HTTPException(status_code=400, detail="Invalid restaurant ID")
    
    restaurant = await db.restaurants.find_one({"_id": ObjectId(restaurant_id)})
    
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")
    
    restaurant["id"] = str(restaurant.pop("_id"))
    return RestaurantResponse(**restaurant)

