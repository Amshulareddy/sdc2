from fastapi import APIRouter, HTTPException, Depends, status
from typing import List
from datetime import datetime
from bson import ObjectId

from app.models.trip import TripCreate, TripUpdate, TripResponse
from app.database import get_database
from app.auth import get_current_user

router = APIRouter()


@router.post("/", response_model=TripResponse, status_code=status.HTTP_201_CREATED)
async def create_trip(trip: TripCreate, current_user: dict = Depends(get_current_user)):
    """Create a new trip"""
    db = get_database()
    
    trip_dict = trip.dict()
    trip_dict["user_id"] = str(current_user["_id"])
    trip_dict["created_at"] = datetime.utcnow()
    trip_dict["updated_at"] = datetime.utcnow()
    
    result = await db.trips.insert_one(trip_dict)
    trip_dict["id"] = str(result.inserted_id)
    
    return TripResponse(**trip_dict)


@router.get("/", response_model=List[TripResponse])
async def get_user_trips(current_user: dict = Depends(get_current_user)):
    """Get all trips for the current user"""
    db = get_database()
    
    trips = await db.trips.find({"user_id": str(current_user["_id"])}).to_list(length=100)
    
    for trip in trips:
        trip["id"] = str(trip.pop("_id"))
    
    return [TripResponse(**trip) for trip in trips]


@router.get("/{trip_id}", response_model=TripResponse)
async def get_trip(trip_id: str, current_user: dict = Depends(get_current_user)):
    """Get a specific trip by ID"""
    db = get_database()
    
    if not ObjectId.is_valid(trip_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid trip ID"
        )
    
    trip = await db.trips.find_one({"_id": ObjectId(trip_id), "user_id": str(current_user["_id"])})
    
    if not trip:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Trip not found"
        )
    
    trip["id"] = str(trip.pop("_id"))
    return TripResponse(**trip)


@router.put("/{trip_id}", response_model=TripResponse)
async def update_trip(
    trip_id: str,
    trip_update: TripUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update a trip"""
    db = get_database()
    
    if not ObjectId.is_valid(trip_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid trip ID"
        )
    
    update_data = trip_update.dict(exclude_unset=True)
    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No data provided for update"
        )
    
    update_data["updated_at"] = datetime.utcnow()
    
    result = await db.trips.update_one(
        {"_id": ObjectId(trip_id), "user_id": str(current_user["_id"])},
        {"$set": update_data}
    )
    
    if result.matched_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Trip not found"
        )
    
    updated_trip = await db.trips.find_one({"_id": ObjectId(trip_id)})
    updated_trip["id"] = str(updated_trip.pop("_id"))
    
    return TripResponse(**updated_trip)


@router.delete("/{trip_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_trip(trip_id: str, current_user: dict = Depends(get_current_user)):
    """Delete a trip"""
    db = get_database()
    
    if not ObjectId.is_valid(trip_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid trip ID"
        )
    
    result = await db.trips.delete_one(
        {"_id": ObjectId(trip_id), "user_id": str(current_user["_id"])}
    )
    
    if result.deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Trip not found"
        )

