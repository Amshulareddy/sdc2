"""
Script to check if sample data exists in the database
"""

import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "tourist_guide")


async def check_data():
    """Check what data exists in the database"""
    client = AsyncIOMotorClient(MONGODB_URI)
    db = client[DATABASE_NAME]
    
    print("Checking database...")
    
    # Count documents
    dest_count = await db.destinations.count_documents({})
    acc_count = await db.accommodations.count_documents({})
    rest_count = await db.restaurants.count_documents({})
    
    print(f"\n📊 Database Counts:")
    print(f"  Destinations: {dest_count}")
    print(f"  Accommodations: {acc_count}")
    print(f"  Restaurants: {rest_count}")
    
    if dest_count > 0:
        print(f"\n📍 Sample Destinations:")
        destinations = await db.destinations.find({}).limit(5).to_list(length=5)
        for dest in destinations:
            city = dest.get("location", {}).get("city", "Unknown")
            print(f"  - {dest.get('name')} in {city}")
    
    if acc_count > 0:
        print(f"\n🏨 Sample Accommodations:")
        accommodations = await db.accommodations.find({}).limit(5).to_list(length=5)
        for acc in accommodations:
            city = acc.get("location", {}).get("city", "Unknown")
            print(f"  - {acc.get('name')} in {city}")
    
    if rest_count > 0:
        print(f"\n🍽️ Sample Restaurants:")
        restaurants = await db.restaurants.find({}).limit(5).to_list(length=5)
        for rest in restaurants:
            city = rest.get("location", {}).get("city", "Unknown")
            print(f"  - {rest.get('name')} in {city}")
    
    if dest_count == 0 and acc_count == 0 and rest_count == 0:
        print("\n❌ Database is empty! Run add_sample_data.py to add sample data.")
    else:
        print("\n✅ Data exists in database!")
        print("\n💡 Try searching for:")
        print("   - 'Paris' or 'paris'")
        print("   - 'New York' or 'new york'")
    
    client.close()


if __name__ == "__main__":
    asyncio.run(check_data())

