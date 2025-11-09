# Troubleshooting Guide

## Issue: "Cannot find path 'backend' because it does not exist"

### Problem
You're not in the project directory. The project is in `C:\Users\NEW\tourist guide plan\`, but you're in `C:\Users\NEW\`.

### Solution

**Step 1: Navigate to the project folder**

In VS Code terminal, run:
```powershell
cd "C:\Users\NEW\tourist guide plan"
```

Or if you're already in `C:\Users\NEW`:
```powershell
cd "tourist guide plan"
```

**Step 2: Verify you're in the right place**

Check that you can see the backend folder:
```powershell
ls
# or
dir
```

You should see:
- `backend` folder
- `frontend` folder
- `README.md`
- etc.

**Step 3: Now navigate to backend**
```powershell
cd backend
```

---

## Issue: "Python was not found"

### Problem
Python is not installed or not in your system PATH.

### Solution

**Option 1: Install Python (Recommended)**

1. Download Python from: https://www.python.org/downloads/
2. **IMPORTANT:** During installation, check ✅ **"Add Python to PATH"**
3. Install Python
4. Restart VS Code
5. Verify installation:
   ```powershell
   python --version
   ```

**Option 2: Use Python from Microsoft Store**

If you see the message about Microsoft Store:
1. Click the message or go to Microsoft Store
2. Install Python from there
3. Restart VS Code

**Option 3: Python is installed but not in PATH**

1. Find where Python is installed (usually `C:\Python39\` or `C:\Users\YOURNAME\AppData\Local\Programs\Python\`)
2. Add it to PATH:
   - Search "Environment Variables" in Windows
   - Edit "Path" variable
   - Add Python installation folder
   - Restart VS Code

---

## Complete Setup from Scratch

If you're starting fresh, follow these steps in order:

### Step 1: Verify Python Installation

```powershell
python --version
```

If this doesn't work, install Python first (see above).

### Step 2: Navigate to Project

```powershell
cd "C:\Users\NEW\tourist guide plan"
```

### Step 3: Verify Project Structure

```powershell
ls
# Should show: backend, frontend, README.md, etc.
```

### Step 4: Backend Setup

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Step 5: Create .env File

In VS Code:
1. Go to `backend` folder in Explorer
2. Right-click → New File
3. Name it `.env`
4. Add content (see below)

### Step 6: Start Backend

```powershell
uvicorn main:app --reload
```

---

## Common Errors and Solutions

### Error: "pip is not recognized"

**Cause:** Python not installed or not in PATH

**Solution:**
1. Install Python (see above)
2. Or use: `python -m pip install -r requirements.txt`

### Error: "Execution Policy" when activating venv

**Cause:** PowerShell execution policy restriction

**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then try activating again:
```powershell
.\venv\Scripts\Activate.ps1
```

### Error: "uvicorn is not recognized"

**Cause:** Not installed or virtual environment not activated

**Solution:**
1. Make sure virtual environment is activated (see `(venv)` in prompt)
2. Install: `pip install -r requirements.txt`
3. Or install directly: `pip install uvicorn`

### Error: "ModuleNotFoundError"

**Cause:** Dependencies not installed or wrong Python environment

**Solution:**
1. Activate virtual environment
2. Reinstall: `pip install -r requirements.txt`

### Error: "MongoDB connection failed"

**Cause:** MongoDB not running

**Solution:**
1. Start MongoDB Compass
2. Or start MongoDB service
3. Verify connection: `mongosh` should work

---

## Quick Fix Commands

If you're stuck, try this complete reset:

```powershell
# Navigate to project
cd "C:\Users\NEW\tourist guide plan"

# Go to backend
cd backend

# Remove old venv (if exists)
Remove-Item -Recurse -Force venv -ErrorAction SilentlyContinue

# Create new venv
python -m venv venv

# Activate
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Verify
python --version
pip --version
```

---

## Still Having Issues?

1. **Check Python installation:**
   ```powershell
   python --version
   pip --version
   ```

2. **Check you're in the right directory:**
   ```powershell
   pwd
   # Should show: C:\Users\NEW\tourist guide plan
   ```

3. **Check project structure:**
   ```powershell
   ls
   # Should show: backend, frontend folders
   ```

4. **Restart VS Code** after installing Python

5. **Check VS Code Python extension** is installed

---

## Getting Help

If you're still stuck:
1. Check the error message carefully
2. Verify Python is installed: `python --version`
3. Verify you're in the project folder: `pwd` or `cd`
4. Check VSCODE_TERMINAL.md for step-by-step guide

