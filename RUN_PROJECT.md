# How to Run Tourist Plan Guide - Complete Commands

## Prerequisites
- MongoDB running
- Python installed
- Node.js installed

---

## Step 1: Start MongoDB

**Option A: MongoDB Compass**
- Open MongoDB Compass
- Click "Connect"

**Option B: Command Line**
```powershell
mongod
```

---

## Step 2: Backend Setup (Terminal 1)

### First Time Setup:
```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Every Time You Run:
```powershell
cd backend
.\venv\Scripts\Activate.ps1
uvicorn main:app --reload
```

**✅ Backend runs at:** http://localhost:8000

---

## Step 3: Frontend Setup (Terminal 2 - New Terminal)

### First Time Setup:
```powershell
cd frontend
npm install
```

### Every Time You Run:
```powershell
cd frontend
npm start
```

**✅ Frontend runs at:** http://localhost:3000

---

## Quick Start Commands (Copy & Paste)

### Terminal 1 (Backend):
```powershell
cd backend
.\venv\Scripts\Activate.ps1
uvicorn main:app --reload
```

### Terminal 2 (Frontend):
```powershell
cd frontend
npm start
```

---

## Useful Commands

### Add Sample Data:
```powershell
cd backend
.\venv\Scripts\Activate.ps1
python add_sample_data.py
```

### Check if Data Exists:
```powershell
cd backend
.\venv\Scripts\Activate.ps1
python check_data.py
```

### Stop Servers:
- Press `Ctrl+C` in the terminal where server is running

---

## Verify Everything Works

1. **Backend Health:** http://localhost:8000/health
   - Should show: `{"status": "healthy"}`

2. **API Docs:** http://localhost:8000/docs
   - Should show Swagger UI

3. **Frontend:** http://localhost:3000
   - Should show homepage

---

## Troubleshooting

### Backend won't start?
- Check MongoDB is running
- Make sure virtual environment is activated (see `(venv)` in prompt)
- Check `.env` file exists in `backend` folder

### Frontend won't start?
- Make sure Node.js is installed: `node --version`
- Delete `node_modules` and run `npm install` again

### Can't connect?
- Verify backend is running: http://localhost:8000/health
- Check frontend `.env` has: `REACT_APP_API_URL=http://localhost:8000`

---

## Complete Setup Checklist

- [ ] MongoDB running
- [ ] Backend terminal: `cd backend` → activate venv → `uvicorn main:app --reload`
- [ ] Frontend terminal: `cd frontend` → `npm start`
- [ ] Backend shows: "Uvicorn running on http://127.0.0.1:8000"
- [ ] Frontend opens at http://localhost:3000
- [ ] Test: http://localhost:8000/health works

---

## That's It!

Once both servers are running, you can:
- Register/Login
- Get recommendations
- Create trips
- Explore all features!

