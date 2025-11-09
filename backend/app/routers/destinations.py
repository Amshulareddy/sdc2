from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from bson import ObjectId

from app.models.destination import DestinationCreate, DestinationUpdate, DestinationResponse
from app.database import get_database

router = APIRouter()


@router.post("/", response_model=DestinationResponse, status_code=201)
async def create_destination(destination: DestinationCreate):
    """Create a new destination"""
    db = get_database()
    
    destination_dict = destination.dict()
    destination_dict["reviews"] = []
    destination_dict["average_rating"] = None
    
    result = await db.destinations.insert_one(destination_dict)
    destination_dict["id"] = str(result.inserted_id)
    
    return DestinationResponse(**destination_dict)


@router.get("/", response_model=List[DestinationResponse])
async def get_destinations(
    city: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    limit: int = Query(50, le=100)
):
    """Get destinations with optional filters"""
    db = get_database()
    
    query = {}
    if city:
        query["location.city"] = {"$regex": city, "$options": "i"}
    if category:
        query["category"] = category
    
    destinations = await db.destinations.find(query).limit(limit).to_list(length=limit)
    
    for dest in destinations:
        dest["id"] = str(dest.pop("_id"))
        if "reviews" not in dest:
            dest["reviews"] = []
        if "average_rating" not in dest:
            dest["average_rating"] = None
    
    return [DestinationResponse(**dest) for dest in destinations]


@router.get("/{destination_id}", response_model=DestinationResponse)
async def get_destination(destination_id: str):
    """Get a specific destination by ID"""
    db = get_database()
    
    if not ObjectId.is_valid(destination_id):
        raise HTTPException(status_code=400, detail="Invalid destination ID")
    
    destination = await db.destinations.find_one({"_id": ObjectId(destination_id)})
    
    if not destination:
        raise HTTPException(status_code=404, detail="Destination not found")
    
    destination["id"] = str(destination.pop("_id"))
    if "reviews" not in destination:
        destination["reviews"] = []
    if "average_rating" not in destination:
        destination["average_rating"] = None
    
    return DestinationResponse(**destination)


@router.put("/{destination_id}", response_model=DestinationResponse)
async def update_destination(destination_id: str, destination_update: DestinationUpdate):
    """Update a destination"""
    db = get_database()
    
    if not ObjectId.is_valid(destination_id):
        raise HTTPException(status_code=400, detail="Invalid destination ID")
    
    update_data = destination_update.dict(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No data provided for update")
    
    result = await db.destinations.update_one(
        {"_id": ObjectId(destination_id)},
        {"$set": update_data}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Destination not found")
    
    updated_destination = await db.destinations.find_one({"_id": ObjectId(destination_id)})
    updated_destination["id"] = str(updated_destination.pop("_id"))
    
    return DestinationResponse(**updated_destination)

