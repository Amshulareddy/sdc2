# Running Tourist Plan Guide in VS Code - Step by Step

This guide will walk you through setting up and running the project entirely within Visual Studio Code.

## Prerequisites

Before starting, ensure you have:
- ✅ **Visual Studio Code** installed ([Download](https://code.visualstudio.com/))
- ✅ **Python extension** for VS Code (we'll install this)
- ✅ **MongoDB** installed and running
- ✅ **Node.js** installed (check with `node --version`)

---

## Step 1: Open the Project in VS Code

1. **Open VS Code**
2. Click **File → Open Folder** (or `Ctrl+K Ctrl+O` on Windows/Linux, `Cmd+K Cmd+O` on Mac)
3. Navigate to and select the `tourist guide plan` folder
4. Click **Select Folder**

You should now see the project structure in the VS Code Explorer sidebar.

---

## Step 2: Install VS Code Extensions

1. Click the **Extensions** icon in the sidebar (or press `Ctrl+Shift+X`)
2. Search for and install these extensions:
   - **Python** (by Microsoft)
   - **ES7+ React/Redux/React-Native snippets** (optional but helpful)
   - **Prettier - Code formatter** (optional)

---

## Step 3: Start MongoDB

**Option A: Using MongoDB Compass (Easiest)**
1. Open MongoDB Compass
2. Click **Connect** - MongoDB will start automatically

**Option B: Using Command Line**
1. In VS Code, open a terminal: **Terminal → New Terminal** (`Ctrl+`` ` or `Ctrl+Shift+`` `)
2. Run:
   ```bash
   mongod
   ```
   (Leave this terminal open if using this method)

**Option C: Windows Service**
- MongoDB may already be running as a Windows service. Check Services panel.

---

## Step 4: Set Up Backend (Python/FastAPI)

### 4.1 Create Virtual Environment

1. Open VS Code terminal: **Terminal → New Terminal** (`Ctrl+`` `)
2. Navigate to backend:
   ```bash
   cd backend
   ```

3. Create virtual environment:
   ```bash
   python -m venv venv
   ```

### 4.2 Activate Virtual Environment

**Windows PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows CMD:**
```cmd
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

You should see `(venv)` appear at the beginning of your terminal prompt.

### 4.3 Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4.4 Create Backend .env File

1. In VS Code Explorer, navigate to `backend` folder
2. Right-click in the folder → **New File**
3. Name it `.env`
4. Add this content:
   ```env
   MONGODB_URI=mongodb://localhost:27017
   DATABASE_NAME=tourist_guide
   SECRET_KEY=your-secret-key-change-this-in-production
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

### 4.5 Select Python Interpreter

1. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
2. Type: `Python: Select Interpreter`
3. Choose the interpreter from `.\venv\Scripts\python.exe` (or `./venv/bin/python` on Mac/Linux)

---

## Step 5: Set Up Frontend (React)

### 5.1 Open New Terminal for Frontend

1. Click the **+** button next to the terminal tabs (or `Ctrl+Shift+`` `)
2. This opens a second terminal tab

### 5.2 Navigate to Frontend and Install Dependencies

In the new terminal:
```bash
cd frontend
npm install
```

This may take a few minutes.

### 5.3 Create Frontend .env File

1. In VS Code Explorer, navigate to `frontend` folder
2. Right-click → **New File**
3. Name it `.env`
4. Add this content:
   ```env
   REACT_APP_API_URL=http://localhost:8000
   ```

---

## Step 6: Run the Backend Server

1. Make sure you're in the **first terminal** (the one with `(venv)` activated)
2. Make sure you're in the `backend` directory:
   ```bash
   cd backend
   ```
   (If not already there)

3. Start the server:
   ```bash
   yuvicorn main:app --reload
   ```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
✅ Connected to MongoDB: tourist_guide
INFO:     Application startup complete.
```

✅ **Backend is now running at http://localhost:8000**

---

## Step 7: Run the Frontend Server

1. Switch to the **second terminal tab** (or create a new one)
2. Make sure you're in the `frontend` directory:
   ```bash
   cd frontend
   ```

3. Start the React app:
   ```bash
   npm start
   ```

You should see:
```
Compiled successfully!

You can now view tourist-guide-frontend in the browser.

  Local:            http://localhost:3000
```

✅ **Frontend is now running at http://localhost:3000**

The browser should open automatically. If not, manually navigate to `http://localhost:3000`

---

## Step 8: Verify Everything Works

1. **Test Backend:**
   - Open browser: http://localhost:8000/health
   - Should show: `{"status": "healthy"}`

2. **Test API Documentation:**
   - Open: http://localhost:8000/docs
   - You should see the Swagger UI with all API endpoints

3. **Test Frontend:**
   - Should be open at http://localhost:3000
   - You should see the homepage

4. **Test the App:**
   - Click **"Sign Up"** button
   - Create an account
   - Login
   - Explore the dashboard!

---

## VS Code Tips & Tricks

### Using Multiple Terminals

VS Code allows you to have multiple terminal tabs:
- **Terminal 1:** Backend server (`uvicorn main:app --reload`)
- **Terminal 2:** Frontend server (`npm start`)
- **Terminal 3:** MongoDB (if running manually)

To create new terminals:
- Click **+** next to terminal tabs
- Or use `Ctrl+Shift+`` ` (backtick)

### Stopping Servers

To stop a running server:
- Click in the terminal where it's running
- Press `Ctrl+C`

### Debugging

**Backend Debugging:**
1. Go to **Run and Debug** panel (`Ctrl+Shift+D`)
2. Click **create a launch.json file**
3. Select **Python → FastAPI**
4. VS Code will create a debug configuration

**Frontend Debugging:**
- Use Chrome DevTools (F12)
- Or install "Debugger for Chrome" extension

### Auto-formatting

VS Code can auto-format your code:
- **Python:** Install "autopep8" or "black" formatter
- **JavaScript/React:** Prettier extension (already mentioned)

---

## Troubleshooting in VS Code

### Backend Issues

**Problem: "Module not found" errors**
- Make sure virtual environment is activated (see `(venv)` in terminal)
- Reinstall: `pip install -r requirements.txt`

**Problem: MongoDB connection error**
- Check MongoDB is running
- Verify `.env` file has correct `MONGODB_URI`

**Problem: Port 8000 already in use**
- Stop other processes using port 8000
- Or change port: `uvicorn main:app --reload --port 8001`

### Frontend Issues

**Problem: npm install fails**
- Delete `node_modules` folder in VS Code
- Delete `package-lock.json`
- Run `npm install` again

**Problem: Can't connect to backend**
- Verify backend is running (check terminal 1)
- Check `.env` file has `REACT_APP_API_URL=http://localhost:8000`
- Restart frontend server

**Problem: Port 3000 already in use**
- React will automatically suggest using port 3001
- Or manually set: Add `PORT=3001` to `.env` file

### VS Code Specific Issues

**Problem: Python extension not working**
- Install Python extension from Extensions marketplace
- Select correct Python interpreter (`Ctrl+Shift+P` → "Python: Select Interpreter")

**Problem: Terminal not showing**
- Press `` Ctrl+` `` (backtick) to toggle terminal
- Or: **View → Terminal**

---

## Quick Reference: VS Code Shortcuts

| Action | Windows/Linux | Mac |
|--------|--------------|-----|
| Open Terminal | `` Ctrl+` `` | `` Cmd+` `` |
| New Terminal | `Ctrl+Shift+` `` | `Cmd+Shift+` `` |
| Command Palette | `Ctrl+Shift+P` | `Cmd+Shift+P` |
| Open Folder | `Ctrl+K Ctrl+O` | `Cmd+K Cmd+O` |
| Save All | `Ctrl+K S` | `Cmd+K S` |
| Find in Files | `Ctrl+Shift+F` | `Cmd+Shift+F` |

---

## Next Steps

Once everything is running:
1. ✅ Explore the codebase in VS Code
2. ✅ Make changes and see them hot-reload
3. ✅ Use VS Code's IntelliSense for code completion
4. ✅ Set breakpoints for debugging
5. ✅ Use Git integration in VS Code

Happy coding! 🚀

