# Fix Installation Issues

## Issue 1: Rust/Cargo Error

### Problem
Some Python packages need Rust to compile. You're seeing:
```
Cargo, the Rust package manager, is not installed or is not on PATH.
```

### Solution: Install Rust (Recommended)

**Option A: Quick Install Rust**

1. Go to: https://rustup.rs/
2. Download and run `rustup-init.exe`
3. Follow the installation prompts (press Enter for defaults)
4. **Restart VS Code** after installation
5. Try installing again:
   ```powershell
   pip install -r requirements.txt
   ```

**Option B: Use Pre-compiled Packages (Faster)**

If you don't want to install Rust, we can modify requirements to use pre-compiled wheels:

1. Update `requirements.txt` to use specific versions that have pre-built wheels
2. Or install packages one by one, skipping problematic ones temporarily

### Quick Fix: Install Without Rust-Dependent Packages First

Try installing packages individually to see which one needs Rust:

```powershell
pip install fastapi uvicorn[standard] pymongo motor python-dotenv pydantic pydantic-settings python-multipart requests email-validator
```

Then try:
```powershell
pip install python-jose passlib
```

If `passlib[bcrypt]` fails, try:
```powershell
pip install passlib[bcrypt] --only-binary :all:
```

Or install Rust (Option A above) - it's the cleanest solution.

---

## Issue 2: Environment Variables in PowerShell

### Problem
You're trying to set environment variables using Linux/Mac syntax:
```powershell
MONGODB_URI=mongodb://localhost:27017  # ❌ This doesn't work in PowerShell
```

PowerShell uses different syntax. **You should NOT type these in terminal!**

### Solution: Create .env File in VS Code

**DO NOT** type those commands in terminal. Instead:

1. **In VS Code Explorer** (left sidebar), navigate to `backend` folder
2. **Right-click** in the `backend` folder (not on a file, in empty space)
3. Click **"New File"**
4. Name it exactly: `.env` (with the dot at the beginning)
5. **Paste this content** into the file:
   ```env
   MONGODB_URI=mongodb://localhost:27017
   DATABASE_NAME=tourist_guide
   SECRET_KEY=your-secret-key-change-this-in-production
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```
6. **Save the file** (`Ctrl+S`)

✅ The `.env` file will be automatically read by the application!

**Visual Guide:**
- VS Code Explorer (left sidebar) → `backend` folder → Right-click → New File → `.env`

---

## Alternative: Set Environment Variables in PowerShell (Not Recommended)

If you really want to set them in terminal (not recommended for this project):

```powershell
$env:MONGODB_URI="mongodb://localhost:27017"
$env:DATABASE_NAME="tourist_guide"
$env:SECRET_KEY="your-secret-key-change-this-in-production"
$env:ALGORITHM="HS256"
$env:ACCESS_TOKEN_EXPIRE_MINUTES="30"
```

**But creating a `.env` file is much better!**

---

## Complete Fix Steps

### Step 1: Install Rust (for package compilation)

1. Go to: https://rustup.rs/
2. Download `rustup-init.exe`
3. Run it and follow prompts
4. Restart VS Code

### Step 2: Create .env File

1. In VS Code, go to `backend` folder
2. Right-click → New File
3. Name: `.env`
4. Paste the content (see above)
5. Save

### Step 3: Reinstall Packages

```powershell
# Make sure you're in backend folder and venv is activated
cd backend
.\venv\Scripts\Activate.ps1

# Try installing again
pip install -r requirements.txt
```

### Step 4: If Still Having Issues

Try installing without Rust-dependent packages first:

```powershell
# Install core packages
pip install fastapi uvicorn[standard] pymongo motor python-dotenv pydantic pydantic-settings python-multipart requests email-validator

# Try installing auth packages
pip install python-jose[cryptography] passlib[bcrypt]
```

If `passlib[bcrypt]` still fails, you can temporarily use a simpler password hashing, but installing Rust is the proper solution.

---

## Quick Checklist

- [ ] Install Rust from https://rustup.rs/
- [ ] Restart VS Code
- [ ] Create `.env` file in `backend` folder (using VS Code, not terminal)
- [ ] Try `pip install -r requirements.txt` again
- [ ] Verify: `pip list` shows all packages installed

---

## Why Rust?

Some Python packages like `cryptography` (used by `python-jose`) and `bcrypt` (used by `passlib`) need to compile native code. Rust is the modern toolchain for this. It's safe to install and won't interfere with Python.

---

## After Fixing

Once everything is installed:

```powershell
# Start the backend server
uvicorn main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
✅ Connected to MongoDB: tourist_guide
```

✅ **Backend is running!**

