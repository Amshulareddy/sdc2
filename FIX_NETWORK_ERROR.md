# Fix "Network Failed" Error on Login

## Quick Checks

### Step 1: Verify Backend is Running

Check your backend terminal - you should see:
```
✅ Backend server ready at http://localhost:8000
INFO:     Application startup complete.
```

**If backend is NOT running:**
- Go to backend terminal
- Run: `uvicorn main:app --reload`

### Step 2: Test Backend in Browser

Open browser and go to:
```
http://localhost:8000/health
```

**Should show:** `{"status": "healthy"}`

**If this doesn't work:** Backend is not accessible

### Step 3: Check Frontend .env File

Make sure `frontend/.env` file exists and contains:
```
REACT_APP_API_URL=http://localhost:8000
```

**If file doesn't exist or is wrong:**
1. Create/edit `frontend/.env`
2. Add: `REACT_APP_API_URL=http://localhost:8000`
3. **Restart frontend** (stop with `Ctrl+C`, then `npm start` again)

---

## Common Issues

### Issue 1: Backend Not Running
**Fix:** Start backend in terminal:
```powershell
cd backend
.\venv\Scripts\Activate.ps1
uvicorn main:app --reload
```

### Issue 2: Wrong API URL
**Fix:** Check `frontend/.env` file has:
```
REACT_APP_API_URL=http://localhost:8000
```

Then **restart frontend** (important - .env changes require restart)

### Issue 3: CORS Error
**Fix:** Backend should already have CORS configured. If not, check `backend/main.py`

### Issue 4: Port Mismatch
**Fix:** Make sure:
- Backend runs on port 8000
- Frontend .env points to port 8000

---

## Step-by-Step Fix

1. **Check backend terminal:**
   - Is it running? (Should see "Uvicorn running")
   - Any errors?

2. **Test backend:**
   - Open: http://localhost:8000/health
   - Should work

3. **Check frontend .env:**
   - File: `frontend/.env`
   - Content: `REACT_APP_API_URL=http://localhost:8000`

4. **Restart frontend:**
   - Stop: `Ctrl+C` in frontend terminal
   - Start: `npm start`

5. **Try login again**

---

## Quick Test

**In browser console (F12):**
```javascript
fetch('http://localhost:8000/health')
  .then(r => r.json())
  .then(console.log)
```

**Should show:** `{status: "healthy"}`

If this fails, backend is not accessible.

---

## Still Not Working?

1. **Check browser console (F12 → Console):**
   - What exact error do you see?
   - Share the error message

2. **Check backend terminal:**
   - Any errors when you try to login?
   - Share any error messages

3. **Verify both are running:**
   - Backend: http://localhost:8000/health works?
   - Frontend: http://localhost:3000 works?

