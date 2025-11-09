# Troubleshooting "Registration failed" Error

## Quick Checks

### 1. Is Backend Running?

Check your terminal where you ran `uvicorn main:app --reload`. You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
✅ Connected to MongoDB: tourist_guide
```

**If backend is not running:**
- Go to backend terminal
- Make sure you're in `backend` folder
- Activate venv: `.\venv\Scripts\Activate.ps1`
- Run: `uvicorn main:app --reload`

### 2. Is MongoDB Running?

The backend needs MongoDB to be running.

**Check:**
- Open MongoDB Compass
- Or check if MongoDB service is running

**If MongoDB is not running:**
- Start MongoDB Compass
- Or start MongoDB service

### 3. Check Browser Console for Errors

1. Press `F12` in your browser
2. Go to **Console** tab
3. Look for red error messages
4. Check **Network** tab for failed API calls

---

## Common Issues and Fixes

### Issue 1: CORS Error

**Error in console:** `CORS policy` or `Access-Control-Allow-Origin`

**Fix:** Backend should already have CORS configured, but verify:
- Backend is running on `http://localhost:8000`
- Frontend `.env` has: `REACT_APP_API_URL=http://localhost:8000`

### Issue 2: Connection Refused

**Error in console:** `Failed to fetch` or `Connection refused`

**Fix:**
- Make sure backend is running
- Check backend terminal for errors
- Verify backend is on port 8000

### Issue 3: MongoDB Connection Error

**Error in backend terminal:** MongoDB connection failed

**Fix:**
- Start MongoDB
- Check `.env` file has: `MONGODB_URI=mongodb://localhost:27017`

### Issue 4: API Endpoint Not Found

**Error:** 404 Not Found

**Fix:**
- Check backend is running
- Verify API endpoint: `http://localhost:8000/api/users/register`
- Test in browser: `http://localhost:8000/health` (should return `{"status": "healthy"}`)

---

## Step-by-Step Debugging

### Step 1: Test Backend Health

Open browser and go to: **http://localhost:8000/health**

Should return: `{"status": "healthy"}`

If this doesn't work, backend is not running properly.

### Step 2: Test API Documentation

Open: **http://localhost:8000/docs**

You should see Swagger UI with all API endpoints.

### Step 3: Test Registration Endpoint Directly

1. Go to: http://localhost:8000/docs
2. Find `/api/users/register` endpoint
3. Click "Try it out"
4. Fill in the form
5. Click "Execute"
6. See if it works

### Step 4: Check Browser Console

1. Open browser DevTools (`F12`)
2. Go to **Console** tab
3. Try registering again
4. Look for error messages
5. Check **Network** tab for the failed request

---

## Quick Fixes

### Fix 1: Restart Backend

1. In backend terminal, press `Ctrl+C` to stop
2. Run again: `uvicorn main:app --reload`

### Fix 2: Check .env Files

**Backend `.env` should have:**
```env
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=tourist_guide
SECRET_KEY=your-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**Frontend `.env` should have:**
```env
REACT_APP_API_URL=http://localhost:8000
```

### Fix 3: Restart Frontend

1. In frontend terminal, press `Ctrl+C` to stop
2. Run again: `npm start`

---

## Check Backend Terminal

Look at your backend terminal for error messages. Common errors:

- **MongoDB connection failed:** Start MongoDB
- **Port already in use:** Change port or stop other services
- **Module not found:** Reinstall packages: `pip install -r requirements.txt`

---

## Still Not Working?

1. **Check both terminals are running:**
   - Terminal 1: Backend (`uvicorn main:app --reload`)
   - Terminal 2: Frontend (`npm start`)

2. **Verify URLs:**
   - Backend: http://localhost:8000
   - Frontend: http://localhost:3000

3. **Check browser console** (`F12`) for specific error messages

4. **Test backend directly:** http://localhost:8000/health

Let me know what error you see in the browser console or backend terminal!

