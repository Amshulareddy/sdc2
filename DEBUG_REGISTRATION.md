# Debug Registration Failed Error

## Step-by-Step Debugging

### Step 1: Check Backend Terminal

Look at your **backend terminal** (where `uvicorn main:app --reload` is running).

**What to look for:**
- Do you see any **red error messages**?
- Does it show: `INFO:     Uvicorn running on http://127.0.0.1:8000`?
- Does it show: `✅ Connected to MongoDB: tourist_guide`?

**If you see errors, copy them and share them.**

### Step 2: Check Browser Console

1. On the registration page, press **`F12`**
2. Click the **"Console"** tab
3. Look for **red error messages**
4. **Copy any errors** you see

### Step 3: Check Network Tab

1. Press **`F12`** in browser
2. Click **"Network"** tab
3. Try registering again
4. Look for a request to `/api/users/register`
5. Click on it
6. Check:
   - **Status code** (should be 200 or 201 if successful)
   - **Response** tab (shows error message from backend)

### Step 4: Test Backend Directly

Open a new browser tab and go to:
```
http://localhost:8000/health
```

**Should show:** `{"status": "healthy"}`

If this doesn't work, backend is not running properly.

---

## Common Issues

### Issue 1: Backend Not Running
**Fix:** Restart backend in terminal

### Issue 2: MongoDB Not Connected
**Error in backend terminal:** MongoDB connection failed
**Fix:** Start MongoDB Compass

### Issue 3: Email Already Exists
**Error:** "Email already registered"
**Fix:** Use a different email or login instead

### Issue 4: Username Already Taken
**Error:** "Username already taken"
**Fix:** Use a different username

---

## What to Share

Please share:
1. **Backend terminal output** (any errors?)
2. **Browser console errors** (F12 → Console)
3. **Network tab response** (F12 → Network → click on register request)
4. **Does http://localhost:8000/health work?**

This will help identify the exact problem!

