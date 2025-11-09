# Python is Installed - Next Steps

## ✅ Python is Already Installed!

The "Modify Setup" dialog means Python 3.14.0 is already installed on your system.

### Step 1: Close the Setup Dialog

1. Click **"Cancel"** on the Python Setup dialog
2. You don't need to modify, repair, or uninstall anything

### Step 2: Verify Python Works

1. **Open VS Code** (if not already open)
2. Open terminal: Press `` Ctrl+` `` (backtick key)
3. Run this command:
   ```powershell
   python --version
   ```

**Expected result:**
- You should see: `Python 3.14.0` (or similar)
- ✅ If you see a version number, Python is working!

**If you see "Python was not found":**
- Python might not be in PATH
- See troubleshooting section below

### Step 3: Verify pip Works

```powershell
pip --version
```

You should see something like: `pip 24.x.x from ...`

---

## Step 4: Continue with Project Setup

Now that Python is installed, continue with the backend setup:

### 4.1 Navigate to Project Folder

```powershell
cd "C:\Users\NEW\tourist guide plan"
```

### 4.2 Go to Backend Folder

```powershell
cd backend
```

### 4.3 Create Virtual Environment

```powershell
python -m venv venv
```

### 4.4 Activate Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

**If you get "Execution Policy" error:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Then try activating again.

You should see `(venv)` at the start of your prompt.

### 4.5 Install Dependencies

```powershell
pip install -r requirements.txt
```

This will take a few minutes. Wait for it to complete.

### 4.6 Create .env File

In VS Code:
1. Go to `backend` folder in Explorer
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

### 4.7 Start Backend Server

```powershell
uvicorn main:app --reload
```

✅ Backend should now be running at http://localhost:8000

---

## Troubleshooting

### "python --version" doesn't work

**Solution 1: Use full path**
```powershell
py --version
```

**Solution 2: Add Python to PATH**
1. Find Python installation (usually `C:\Users\YOURNAME\AppData\Local\Programs\Python\Python314\`)
2. Search "Environment Variables" in Windows
3. Edit "Path" variable
4. Add: `C:\Users\YOURNAME\AppData\Local\Programs\Python\Python314\`
5. Add: `C:\Users\YOURNAME\AppData\Local\Programs\Python\Python314\Scripts\`
6. Restart VS Code

**Solution 3: Reinstall with PATH**
1. Run the Python installer again
2. Click "Modify" (from the dialog you saw)
3. Make sure "Add Python to PATH" is checked
4. Click "Install"

### "pip is not recognized"

Use:
```powershell
python -m pip --version
```

Or:
```powershell
py -m pip --version
```

---

## Quick Checklist

- [x] Python is installed (you saw the Modify Setup dialog)
- [ ] Close the setup dialog (click Cancel)
- [ ] Verify: `python --version` works
- [ ] Navigate to project: `cd "C:\Users\NEW\tourist guide plan"`
- [ ] Go to backend: `cd backend`
- [ ] Create venv: `python -m venv venv`
- [ ] Activate venv: `.\venv\Scripts\Activate.ps1`
- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Create .env file
- [ ] Start server: `uvicorn main:app --reload`

---

## Next: Frontend Setup

Once backend is running, open a **new terminal** and:

```powershell
cd frontend
npm install
npm start
```

See [VSCODE_TERMINAL.md](./VSCODE_TERMINAL.md) for complete instructions.

