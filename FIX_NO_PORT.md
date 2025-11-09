# Fix: Server Not Showing Port

## Problem
Server starts but doesn't show "Uvicorn running on http://..." message.

## Solution 1: Use Explicit Command

Stop the current server (`Ctrl+C`) and run:

```powershell
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

This explicitly sets the host and port.

---

## Solution 2: Use Python Script

Stop the current server and run:

```powershell
python start_server.py
```

This will show clear messages about where the server is running.

---

## Solution 3: Check for Errors

1. **Look at your terminal** - scroll up to see if there are any errors
2. **Check MongoDB** - make sure MongoDB is running
3. **Check .env file** - make sure it exists in `backend` folder

---

## Quick Test

Even if you don't see the port message, **test if server is running:**

Open browser and go to:
- http://localhost:8000/health
- http://localhost:8000/docs

If these work, the server IS running, just not showing the message.

---

## Most Likely Fix

Run this command instead:

```powershell
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

This should show:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

