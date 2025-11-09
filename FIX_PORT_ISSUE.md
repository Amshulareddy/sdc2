# Fix Port Not Opening Issue

## Quick Checks

### Step 1: Check if Server is Running

Look at your terminal - you should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

If you DON'T see this line, the server might not have started properly.

### Step 2: Test if Port is Open

Open a browser and go to:
```
http://localhost:8000/health
```

**If it works:** You should see `{"status": "healthy"}`
**If it doesn't work:** Port is not accessible

---

## Common Issues & Fixes

### Issue 1: Port 8000 Already in Use

**Check:**
```powershell
netstat -ano | findstr :8000
```

**Fix:** Use a different port:
```powershell
uvicorn main:app --reload --port 8001
```

Then update frontend `.env`:
```
REACT_APP_API_URL=http://localhost:8001
```

### Issue 2: Server Crashed After Startup

**Check terminal for errors** - look for red error messages

**Fix:** 
- Check MongoDB is running
- Check `.env` file exists and is correct
- Restart server

### Issue 3: Firewall Blocking Port

**Fix:**
- Windows Firewall might be blocking
- Try accessing http://127.0.0.1:8000 instead of localhost

### Issue 4: Server Output Cut Off

**Fix:** Scroll up in terminal to see full output

---

## Restart Server Properly

1. **Stop server:** Press `Ctrl+C` in terminal
2. **Wait for it to stop completely**
3. **Start again:**
   ```powershell
   uvicorn main:app --reload
   ```
4. **Look for:** `INFO:     Uvicorn running on http://127.0.0.1:8000`

---

## Quick Test Commands

**Check if port is listening:**
```powershell
netstat -ano | findstr :8000
```

**Test backend directly:**
```powershell
curl http://localhost:8000/health
```

Or open in browser: http://localhost:8000/health

---

## Still Not Working?

1. **Check terminal for errors** - share any red error messages
2. **Check MongoDB is running**
3. **Try different port:** `uvicorn main:app --reload --port 8001`
4. **Check Windows Firewall settings**

