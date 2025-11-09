# Verify Package Installation

## Check if You're in the Right Terminal

The `>>` prompt means you're in a **Python interactive shell**, not PowerShell!

### Exit Python Shell

1. Type:
   ```python
   exit()
   ```
   Or press `Ctrl+Z` then Enter

2. You should see `(venv) PS C:\Users\NEW\tourist guide plan\backend>` prompt

### Make Sure Virtual Environment is Activated

You should see `(venv)` at the start of your prompt. If not:

```powershell
cd "C:\Users\NEW\tourist guide plan\backend"
.\venv\Scripts\Activate.ps1
```

---

## Verify Packages Are Installed

### Check All Installed Packages

```powershell
pip list
```

You should see:
- fastapi
- uvicorn
- pymongo
- motor
- python-dotenv
- pydantic
- pydantic-settings
- python-multipart
- requests
- email-validator
- python-jose (if Rust was installed)
- passlib (if Rust was installed)

### Check Specific Package

```powershell
pip show fastapi
```

Should show package details if installed.

---

## If Packages Are Missing

### Install Core Packages (No Rust Needed)

```powershell
pip install fastapi uvicorn[standard] pymongo motor python-dotenv pydantic pydantic-settings python-multipart requests email-validator
```

### Install Auth Packages (Need Rust)

```powershell
pip install python-jose[cryptography] passlib[bcrypt]
```

If this fails, install Rust first (see FIX_INSTALLATION_ISSUES.md)

---

## Quick Test

Try importing a package to verify:

```powershell
python -c "import fastapi; print('FastAPI installed!')"
```

Should print: `FastAPI installed!`

---

## Next Steps

Once packages are verified:

1. ✅ Create `.env` file in `backend` folder
2. ✅ Start backend server:
   ```powershell
   uvicorn main:app --reload
   ```

---

## Common Issues

### "Command not found" or "pip is not recognized"

- Make sure virtual environment is activated (see `(venv)` in prompt)
- Try: `python -m pip list` instead of `pip list`

### Packages installed but import fails

- Make sure you're using the correct Python (the one in venv)
- Verify: `python --version` and `pip list` show packages

### Still in Python shell

- Type `exit()` to leave Python shell
- You should see PowerShell prompt: `PS C:\...>`

