"""
Script to add sample data to the database for testing recommendations
Run this once to populate the database with sample destinations, accommodations, and restaurants
"""

import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "tourist_guide")


async def add_sample_data():
    """Add sample data to the database"""
    client = AsyncIOMotorClient(MONGODB_URI)
    db = client[DATABASE_NAME]
    
    print("Adding sample data...")
    
    # Sample Destinations
    destinations = [
        {
            "name": "Eiffel Tower",
            "description": "Iconic iron lattice tower in Paris, France",
            "location": {
                "latitude": 48.8584,
                "longitude": 2.2945,
                "address": "Champ de Mars, 5 Avenue Anatole France",
                "city": "Paris",
                "country": "France"
            },
            "category": "historical",
            "best_time_to_visit": "April to October",
            "entry_fee": 29.40,
            "opening_hours": "9:00 AM - 11:45 PM",
            "tags": ["historical", "landmark", "architecture"]
        },
        {
            "name": "Statue of Liberty",
            "description": "Famous symbol of freedom in New York Harbor",
            "location": {
                "latitude": 40.6892,
                "longitude": -74.0445,
                "address": "Liberty Island",
                "city": "New York",
                "country": "USA"
            },
            "category": "historical",
            "best_time_to_visit": "May to September",
            "entry_fee": 24.50,
            "opening_hours": "8:30 AM - 4:00 PM",
            "tags": ["historical", "landmark", "monument"]
        },
        {
            "name": "Central Park",
            "description": "Large public park in Manhattan, New York",
            "location": {
                "latitude": 40.7829,
                "longitude": -73.9654,
                "address": "Central Park",
                "city": "New York",
                "country": "USA"
            },
            "category": "natural",
            "best_time_to_visit": "All year round",
            "entry_fee": 0,
            "opening_hours": "6:00 AM - 1:00 AM",
            "tags": ["nature", "park", "recreation"]
        },
        {
            "name": "Louvre Museum",
            "description": "World's largest art museum in Paris",
            "location": {
                "latitude": 48.8606,
                "longitude": 2.3376,
                "address": "Rue de Rivoli",
                "city": "Paris",
                "country": "France"
            },
            "category": "cultural",
            "best_time_to_visit": "All year round",
            "entry_fee": 17.00,
            "opening_hours": "9:00 AM - 6:00 PM",
            "tags": ["museum", "art", "culture"]
        }
    ]
    
    # Sample Accommodations
    accommodations = [
        {
            "name": "Grand Hotel Paris",
            "description": "Luxury hotel in the heart of Paris",
            "location": {
                "latitude": 48.8566,
                "longitude": 2.3522,
                "address": "2 Rue Scribe",
                "city": "Paris",
                "country": "France"
            },
            "type": "hotel",
            "price_per_night": 250.00,
            "rating": 4.5,
            "amenities": ["WiFi", "Pool", "Spa", "Restaurant"],
            "booking_link": "https://example.com/book/grand-hotel-paris"
        },
        {
            "name": "Manhattan Suites",
            "description": "Modern hotel in downtown Manhattan",
            "location": {
                "latitude": 40.7589,
                "longitude": -73.9851,
                "address": "123 Broadway",
                "city": "New York",
                "country": "USA"
            },
            "type": "hotel",
            "price_per_night": 180.00,
            "rating": 4.2,
            "amenities": ["WiFi", "Gym", "Breakfast"],
            "booking_link": "https://example.com/book/manhattan-suites"
        },
        {
            "name": "Budget Hostel NYC",
            "description": "Affordable accommodation in Brooklyn",
            "location": {
                "latitude": 40.6782,
                "longitude": -73.9442,
                "address": "456 Main St",
                "city": "New York",
                "country": "USA"
            },
            "type": "hostel",
            "price_per_night": 45.00,
            "rating": 3.8,
            "amenities": ["WiFi", "Shared Kitchen"],
            "booking_link": "https://example.com/book/budget-hostel"
        }
    ]
    
    # Sample Restaurants
    restaurants = [
        {
            "name": "Le Bistro Parisien",
            "description": "Authentic French cuisine in Paris",
            "location": {
                "latitude": 48.8566,
                "longitude": 2.3522,
                "address": "15 Rue de la Paix",
                "city": "Paris",
                "country": "France"
            },
            "cuisine_type": "French",
            "price_range": "$$$",
            "rating": 4.6,
            "dietary_options": ["vegetarian"],
            "opening_hours": "12:00 PM - 11:00 PM",
            "booking_link": "https://example.com/book/le-bistro"
        },
        {
            "name": "NYC Pizza Corner",
            "description": "Best pizza in New York",
            "location": {
                "latitude": 40.7589,
                "longitude": -73.9851,
                "address": "789 5th Avenue",
                "city": "New York",
                "country": "USA"
            },
            "cuisine_type": "Italian",
            "price_range": "$$",
            "rating": 4.4,
            "dietary_options": ["vegetarian", "vegan"],
            "opening_hours": "11:00 AM - 11:00 PM",
            "booking_link": "https://example.com/book/nyc-pizza"
        },
        {
            "name": "Brooklyn Diner",
            "description": "Classic American diner experience",
            "location": {
                "latitude": 40.6782,
                "longitude": -73.9442,
                "address": "321 Atlantic Ave",
                "city": "New York",
                "country": "USA"
            },
            "cuisine_type": "American",
            "price_range": "$",
            "rating": 4.0,
            "dietary_options": [],
            "opening_hours": "7:00 AM - 10:00 PM"
        }
    ]
    
    # Insert data
    if destinations:
        result = await db.destinations.insert_many(destinations)
        print(f"✅ Added {len(result.inserted_ids)} destinations")
    
    if accommodations:
        result = await db.accommodations.insert_many(accommodations)
        print(f"✅ Added {len(result.inserted_ids)} accommodations")
    
    if restaurants:
        result = await db.restaurants.insert_many(restaurants)
        print(f"✅ Added {len(result.inserted_ids)} restaurants")
    
    print("\n✅ Sample data added successfully!")
    print("You can now try getting recommendations again.")
    
    client.close()


if __name__ == "__main__":
    asyncio.run(add_sample_data())

