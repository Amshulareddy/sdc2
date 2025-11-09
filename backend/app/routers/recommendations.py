from fastapi import APIRouter, HTTPException, Depends
from typing import List, Optional
from pydantic import BaseModel

from app.database import get_database
from app.auth import get_current_user

router = APIRouter()


class RecommendationRequest(BaseModel):
    destination: Optional[str] = None
    budget: Optional[float] = None
    travel_duration: Optional[int] = None  # in days
    interests: Optional[List[str]] = []


class RecommendationResponse(BaseModel):
    destinations: List[dict] = []
    accommodations: List[dict] = []
    restaurants: List[dict] = []
    activities: List[dict] = []


@router.post("/", response_model=RecommendationResponse)
async def get_recommendations(
    request: RecommendationRequest,
    current_user: dict = Depends(get_current_user)
):
    """Get personalized recommendations based on user preferences and request"""
    try:
        db = get_database()
        
        # Get user preferences
        user = await db.users.find_one({"_id": current_user["_id"]})
        user_prefs = {}
        if user and user.get("preferences"):
            user_prefs = user.get("preferences", {})
        
        # Build query based on preferences and request
        destination_query = {}
        accommodation_query = {}
        restaurant_query = {}
        
        # Destination filters
        if request.destination:
            # Search in city, country, or name
            search_term = request.destination.strip()
            destination_query["$or"] = [
                {"location.city": {"$regex": search_term, "$options": "i"}},
                {"location.country": {"$regex": search_term, "$options": "i"}},
                {"name": {"$regex": search_term, "$options": "i"}}
            ]
        
        if user_prefs.get("interests"):
            # Only add interests filter if no destination search (to avoid conflicts)
            if not request.destination:
                destination_query["tags"] = {"$in": user_prefs["interests"]}
        
        # Accommodation filters
        if request.destination:
            search_term = request.destination.strip()
            accommodation_query["$or"] = [
                {"location.city": {"$regex": search_term, "$options": "i"}},
                {"location.country": {"$regex": search_term, "$options": "i"}},
                {"name": {"$regex": search_term, "$options": "i"}}
            ]
        
        if user_prefs.get("accommodation_type"):
            accommodation_query["type"] = user_prefs["accommodation_type"]
        
        budget = request.budget or (user_prefs.get("budget_range", {}).get("max") if user_prefs.get("budget_range") else None)
        if budget:
            # Estimate accommodation budget (assuming 30% of total budget for accommodation)
            accommodation_budget = budget * 0.3 / (request.travel_duration or 7)
            accommodation_query["price_per_night"] = {"$lte": accommodation_budget}
        
        # Restaurant filters
        if request.destination:
            search_term = request.destination.strip()
            restaurant_query["$or"] = [
                {"location.city": {"$regex": search_term, "$options": "i"}},
                {"location.country": {"$regex": search_term, "$options": "i"}},
                {"name": {"$regex": search_term, "$options": "i"}}
            ]
        
        if user_prefs.get("dietary_restrictions"):
            restaurant_query["dietary_options"] = {"$in": user_prefs["dietary_restrictions"]}
        
        # Fetch recommendations (return empty lists if no data found - this is normal)
        destinations = await db.destinations.find(destination_query).limit(10).to_list(length=10)
        accommodations = await db.accommodations.find(accommodation_query).limit(10).to_list(length=10)
        restaurants = await db.restaurants.find(restaurant_query).limit(10).to_list(length=10)
        
        # Format results
        for dest in destinations:
            dest["id"] = str(dest.pop("_id"))
        
        for acc in accommodations:
            acc["id"] = str(acc.pop("_id"))
        
        for rest in restaurants:
            rest["id"] = str(rest.pop("_id"))
        
        return RecommendationResponse(
            destinations=destinations,
            accommodations=accommodations,
            restaurants=restaurants,
            activities=destinations  # Using destinations as activities for now
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting recommendations: {str(e)}")


@router.get("/destinations", response_model=List[dict])
async def get_destination_recommendations(
    city: Optional[str] = None,
    current_user: dict = Depends(get_current_user)
):
    """Get destination recommendations"""
    db = get_database()
    
    query = {}
    if city:
        query["location.city"] = {"$regex": city, "$options": "i"}
    
    # Get user preferences
    user = await db.users.find_one({"_id": current_user["_id"]})
    if user:
        user_prefs = user.get("preferences", {})
        if user_prefs and user_prefs.get("interests"):
            query["tags"] = {"$in": user_prefs["interests"]}
    
    destinations = await db.destinations.find(query).limit(20).to_list(length=20)
    
    for dest in destinations:
        dest["id"] = str(dest.pop("_id"))
    
    return destinations

