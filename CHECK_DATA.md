# Check if Sample Data Exists

## Quick Check

Run this to see if data is in the database:

```powershell
cd backend
.\venv\Scripts\Activate.ps1
python check_data.py
```

This will show:
- How many destinations, accommodations, and restaurants exist
- Sample names and cities
- Whether you need to add data again

---

## If Data is Missing

If the script shows 0 items, run the add sample data script again:

```powershell
python add_sample_data.py
```

---

## Search Tips

When searching for recommendations, try:
- **"Paris"** or **"paris"** (case doesn't matter)
- **"New York"** or **"new york"** or **"newyork"**
- Leave destination empty to see all recommendations

---

## Common Issues

1. **Data not added**: Run `add_sample_data.py` again
2. **Search too specific**: Try just "Paris" or "New York"
3. **Case sensitivity**: Should work with any case, but try exact matches

