# How to Add Sample Data

The database is empty, which is why you're not seeing recommendations. Here's how to add sample data:

## Quick Method: Run the Script

### Step 1: Make sure backend is running
Your backend should be running with `uvicorn main:app --reload`

### Step 2: Open a new terminal
In VS Code, open a new terminal tab (click the `+` button)

### Step 3: Run the script
```powershell
cd backend
.\venv\Scripts\Activate.ps1
python add_sample_data.py
```

You should see:
```
✅ Added 4 destinations
✅ Added 3 accommodations
✅ Added 3 restaurants
✅ Sample data added successfully!
```

### Step 4: Try recommendations again
Go back to your browser and click "Get Recommendations" again. You should now see results!

---

## What Data Will Be Added

- **4 Destinations**: Eiffel Tower, Statue of Liberty, Central Park, Louvre Museum
- **3 Accommodations**: Hotels and hostels in Paris and New York
- **3 Restaurants**: French, Italian, and American restaurants

---

## After Adding Data

Try searching for:
- **Destination**: "Paris" or "New York"
- **Budget**: Any amount
- **Duration**: Any number of days

You should now see recommendations!

