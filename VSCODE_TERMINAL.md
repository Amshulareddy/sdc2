# Running in VS Code Terminal - Quick Guide

This guide shows you exactly what commands to run in VS Code's integrated terminal.

## 🚀 Quick Start

### Step 1: Open VS Code Terminal

Press `` Ctrl+` `` (backtick key) or go to **Terminal → New Terminal**

You'll see a terminal at the bottom of VS Code.

### Step 1.5: Navigate to Project Folder

**IMPORTANT:** First, make sure you're in the project directory!

```powershell
cd "C:\Users\NEW\tourist guide plan"
```

Verify you're in the right place:
```powershell
ls
# or
dir
```

You should see: `backend`, `frontend`, `README.md`, etc.

---

## Step 2: Backend Setup (Terminal 1)

### 2.0 Check Python Installation

**First, verify Python is installed:**

```powershell
python --version
```

**If you see "Python was not found":**

👉 **See [INSTALL_PYTHON.md](./INSTALL_PYTHON.md) for detailed installation instructions!**

Quick steps:
1. Install Python from: https://www.python.org/downloads/
   - OR use Microsoft Store (click the link in the error message)
2. **IMPORTANT:** Check ✅ "Add Python to PATH" during installation
3. **Close and restart VS Code completely**
4. Try `python --version` again

### 2.1 Navigate to Backend Folder

```powershell
cd backend
```

### 2.2 Create Virtual Environment

```bash
python -m venv venv
```

### 2.3 Activate Virtual Environment

**Windows PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**If you get "Execution Policy" error:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Then try activating again.

**Windows CMD:**
```cmd
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

✅ You should see `(venv)` at the start of your terminal prompt.

### 2.4 Install Dependencies

```bash
pip install -r requirements.txt
```

### 2.5 Create .env File

**Option A: Using VS Code**
1. In Explorer, go to `backend` folder
2. Right-click → New File
3. Name it `.env`
4. Paste this:
```env
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=tourist_guide
SECRET_KEY=your-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**Option B: Using Terminal**
```bash
# Windows PowerShell
@"
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=tourist_guide
SECRET_KEY=your-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
"@ | Out-File -FilePath .env -Encoding utf8
```

### 2.6 Start Backend Server

```bash
uvicorn main:app --reload
```

✅ **Backend running at http://localhost:8000**

**Keep this terminal open!** The server needs to keep running.

---

## Step 3: Frontend Setup (Terminal 2)

### 3.1 Open New Terminal

Click the **`+`** button next to the terminal tabs (or press `Ctrl+Shift+` `` ` ``)

This creates a second terminal tab.

### 3.2 Navigate to Frontend Folder

```bash
cd frontend
```

### 3.3 Install Dependencies

```bash
npm install
```

⏳ This may take 2-3 minutes.

### 3.4 Create .env File

**Option A: Using VS Code**
1. In Explorer, go to `frontend` folder
2. Right-click → New File
3. Name it `.env`
4. Paste this:
```env
REACT_APP_API_URL=http://localhost:8000
```

**Option B: Using Terminal**
```bash
# Windows PowerShell
"REACT_APP_API_URL=http://localhost:8000" | Out-File -FilePath .env -Encoding utf8
```

### 3.5 Start Frontend Server

```bash
npm start
```

✅ **Frontend running at http://localhost:3000**

Browser should open automatically!

---

## 📋 Complete Command Summary

### Terminal 1 (Backend):
```powershell
# First, navigate to project folder
cd "C:\Users\NEW\tourist guide plan"

# Then go to backend
cd backend

# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Start server
uvicorn main:app --reload
```

### Terminal 2 (Frontend):
```bash
cd frontend
npm install
npm start
```

---

## ✅ Verify It's Working

1. **Backend Health Check:**
   - Open browser: http://localhost:8000/health
   - Should show: `{"status": "healthy"}`

2. **API Documentation:**
   - Open: http://localhost:8000/docs
   - See all available endpoints

3. **Frontend:**
   - Should be at: http://localhost:3000
   - See the homepage

---

## 🛑 Stopping Servers

To stop a server:
1. Click in the terminal where it's running
2. Press `Ctrl+C`
3. Confirm with `Y` if prompted

---

## 🔄 VS Code Terminal Tips

### Multiple Terminals
- **Create new terminal:** Click `+` or `Ctrl+Shift+` ` ` 
- **Switch terminals:** Click on terminal tabs
- **Split terminal:** Click `Split Terminal` icon or `Ctrl+Shift+5`

### Terminal Navigation
- **Clear terminal:** `Ctrl+K` (clears but keeps history)
- **Scroll up/down:** Mouse wheel or scrollbar
- **Copy text:** Select text and `Ctrl+C`
- **Paste:** `Ctrl+V` or right-click

### Terminal Types
You can change terminal type:
- Click dropdown next to `+`
- Choose: PowerShell, Command Prompt, Git Bash, etc.

---

## 🐛 Common Issues

### "Command not found"
- Make sure you're in the correct directory (`cd backend` or `cd frontend`)
- Check if Python/Node is installed: `python --version` or `node --version`

### "Port already in use"
- Backend: Change port: `uvicorn main:app --reload --port 8001`
- Frontend: React will automatically use port 3001

### "Module not found" (Backend)
- Make sure virtual environment is activated (see `(venv)` in prompt)
- Run: `pip install -r requirements.txt` again

### "npm install fails" (Frontend)
- Delete `node_modules` folder
- Run `npm install` again

### MongoDB Connection Error
- Make sure MongoDB is running
- Check `.env` file has correct `MONGODB_URI`

---

## 📝 Quick Reference

| Action | Command |
|--------|---------|
| Open Terminal | `` Ctrl+` `` |
| New Terminal | `Ctrl+Shift+` ` ` |
| Stop Server | `Ctrl+C` |
| Clear Terminal | `Ctrl+K` |
| Split Terminal | `Ctrl+Shift+5` |

---

## 🎯 Next Steps

Once both servers are running:
1. ✅ Test the app at http://localhost:3000
2. ✅ Create an account
3. ✅ Explore the features
4. ✅ Check API docs at http://localhost:8000/docs

Happy coding! 🚀

