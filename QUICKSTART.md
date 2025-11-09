# Quick Start Guide - Tourist Plan Guide

## 🚀 Run the Project in 5 Steps

### Step 1: Start MongoDB
Make sure MongoDB is running on your system.

**Windows:**
- Open MongoDB Compass, or
- Start MongoDB service from Services panel

**Linux/Mac:**
```bash
sudo systemctl start mongod
# or
mongod
```

### Step 2: Backend Setup

Open **Terminal/PowerShell** and run:

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# Windows CMD:
venv\Scripts\activate.bat
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file (copy the example)
# Windows PowerShell:
Copy-Item .env.example .env
# Linux/Mac:
cp .env.example .env

# Start backend server
uvicorn main:app --reload
```

✅ Backend will run at: **http://localhost:8000**

### Step 3: Frontend Setup

Open a **NEW Terminal/PowerShell** window and run:

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Create .env file
# Windows PowerShell:
Copy-Item .env.example .env
# Linux/Mac:
cp .env.example .env

# Start frontend server
npm start
```

✅ Frontend will open at: **http://localhost:3000**

### Step 4: Verify

1. Check backend: Open http://localhost:8000/health (should show `{"status": "healthy"}`)
2. Check frontend: Browser should open automatically at http://localhost:3000
3. Check API docs: http://localhost:8000/docs

### Step 5: Test the App

1. Click **"Sign Up"** on the homepage
2. Create an account
3. Login
4. Explore the dashboard!

---

## 📝 Important Notes

- **Keep both terminals open** - one for backend, one for frontend
- **MongoDB must be running** before starting the backend
- If ports 8000 or 3000 are busy, the apps will suggest alternative ports

## 🐛 Troubleshooting

**Backend won't start?**
- Check MongoDB is running: `mongosh` should connect
- Make sure virtual environment is activated (you should see `(venv)` in terminal)
- Check if port 8000 is free

**Frontend won't start?**
- Make sure Node.js is installed: `node --version`
- Delete `node_modules` folder and run `npm install` again
- Check if port 3000 is free

**Can't connect to API?**
- Verify backend is running on http://localhost:8000
- Check `.env` file in frontend has: `REACT_APP_API_URL=http://localhost:8000`

---

## 📚 More Help

For detailed instructions, see [SETUP.md](./SETUP.md)

