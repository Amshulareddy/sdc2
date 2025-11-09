# Test if Port 8000 is Working

## Your Server is Running! ✅

I can see in your terminal:
- ✅ Connected to MongoDB: tourist_guide
- ✅ Backend server ready at http://localhost:8000
- ✅ Application startup complete

The server IS running! Now let's verify the port is accessible.

---

## Step 1: Test in Browser

Open your browser and go to:

**Option 1:**
```
http://localhost:8000/health
```

**Option 2:**
```
http://127.0.0.1:8000/health
```

**Expected result:** You should see:
```json
{"status": "healthy"}
```

---

## Step 2: Test API Documentation

Go to:
```
http://localhost:8000/docs
```

**Expected result:** You should see Swagger UI with all API endpoints

---

## Step 3: Test Root Endpoint

Go to:
```
http://localhost:8000/
```

**Expected result:** You should see:
```json
{
  "message": "Welcome to Tourist Plan Guide API",
  "version": "1.0.0",
  "docs": "/docs"
}
```

---

## If Browser Shows "Can't Connect"

### Check 1: Firewall
Windows Firewall might be blocking. Try:
- http://127.0.0.1:8000/health (instead of localhost)

### Check 2: Port in Use
Run in terminal:
```powershell
netstat -ano | findstr :8000
```

If you see output, port is in use (which is good - means server is running!)

### Check 3: Try Different Browser
- Try Chrome, Edge, or Firefox

---

## Quick Test Commands

**In PowerShell:**
```powershell
# Test if port responds
Invoke-WebRequest -Uri http://localhost:8000/health
```

**Or use curl (if installed):**
```powershell
curl http://localhost:8000/health
```

---

## What "Port Not Opening" Might Mean

1. **Browser can't connect** → Check firewall, try 127.0.0.1
2. **Frontend can't connect** → Check frontend .env file
3. **Port message not showing** → But server IS running (you see the ✅ messages)

---

## Your Server Status

Based on your terminal, the server IS running on port 8000!

Try opening http://localhost:8000/health in your browser and tell me what you see.

