# How to Install Python on Windows

## Option 1: Install from Python.org (Recommended)

This is the best option because you have full control over the installation.

### Step 1: Download Python

1. Go to: https://www.python.org/downloads/
2. Click the big yellow **"Download Python"** button
3. **IMPORTANT:** Make sure you download the **.exe** file (Windows installer)
   - ✅ Correct: `python-3.12.0-amd64.exe` (or similar .exe file)
   - ❌ Wrong: `.msix` files, `.zip` files, or source code
4. The file should be around 25-30 MB and end in `.exe`

### Step 2: Install Python

1. **Run the installer** (python-3.x.x.exe)
2. **IMPORTANT:** Check ✅ **"Add Python to PATH"** at the bottom
3. Click **"Install Now"**
4. Wait for installation to complete
5. Click **"Close"** when done

### Step 3: Verify Installation

1. **Close VS Code completely** (if it's open)
2. **Reopen VS Code**
3. Open a new terminal: `` Ctrl+` ``
4. Run:
   ```powershell
   python --version
   ```
5. You should see something like: `Python 3.12.0`

✅ **Python is now installed!**

---

## Option 2: Install from Microsoft Store (Easier but less control)

If you prefer the Microsoft Store method:

### Step 1: Open Microsoft Store

1. Click the **"Microsoft Store"** link in the error message, OR
2. Open Microsoft Store app
3. Search for **"Python 3.12"** or **"Python"**

### Step 2: Install

1. Click **"Get"** or **"Install"**
2. Wait for installation
3. Python will be automatically added to PATH

### Step 3: Verify Installation

1. **Close VS Code completely**
2. **Reopen VS Code**
3. Open terminal: `` Ctrl+` ``
4. Run:
   ```powershell
   python --version
   ```

✅ **Python is now installed!**

---

## Option 3: Fix "App execution aliases" Issue

If Windows keeps redirecting you to Microsoft Store even after installing Python:

### Disable App Execution Aliases

1. Press `Windows Key + I` to open Settings
2. Go to **Apps** → **Advanced app settings** → **App execution aliases**
3. Find **"python.exe"** and **"python3.exe"**
4. Turn **OFF** both toggles
5. Close Settings

This prevents Windows from redirecting to Microsoft Store.

---

## After Installing Python

Once Python is installed, continue with the project setup:

### 1. Navigate to Project

```powershell
cd "C:\Users\NEW\tourist guide plan"
```

### 2. Verify Python Works

```powershell
python --version
pip --version
```

### 3. Continue with Backend Setup

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

---

## Troubleshooting

### "python is not recognized" after installation

**Solution:**
1. Make sure you checked ✅ "Add Python to PATH" during installation
2. **Restart VS Code** completely
3. Try again: `python --version`

### "pip is not recognized"

**Solution:**
1. Use: `python -m pip --version` instead
2. Or reinstall Python with "Add Python to PATH" checked

### Still having issues?

1. Check Python installation location:
   - Usually: `C:\Python39\` or `C:\Users\YOURNAME\AppData\Local\Programs\Python\`
2. Manually add to PATH:
   - Search "Environment Variables" in Windows
   - Edit "Path" variable
   - Add Python folder and `Scripts` folder
   - Example: `C:\Python39\` and `C:\Python39\Scripts\`
3. Restart VS Code

---

## Quick Test

After installation, test everything works:

```powershell
# Check Python
python --version

# Check pip
pip --version

# Check Python location
where python
```

All three commands should work without errors.

---

## Next Steps

Once Python is installed and verified:

1. ✅ Navigate to project: `cd "C:\Users\NEW\tourist guide plan"`
2. ✅ Go to backend: `cd backend`
3. ✅ Create virtual environment: `python -m venv venv`
4. ✅ Activate: `.\venv\Scripts\Activate.ps1`
5. ✅ Install dependencies: `pip install -r requirements.txt`
6. ✅ Start server: `uvicorn main:app --reload`

See [VSCODE_TERMINAL.md](./VSCODE_TERMINAL.md) for complete setup instructions.

