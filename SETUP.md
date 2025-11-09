# How to Run the Tourist Plan Guide Project

This guide will walk you through setting up and running both the backend and frontend of the Tourist Plan Guide application.

## Prerequisites

Before you begin, make sure you have the following installed:

- **Node.js** (v16 or higher) - [Download](https://nodejs.org/)
- **Python** (v3.8 or higher) - [Download](https://www.python.org/downloads/)
- **MongoDB** (v4.4 or higher) - [Download](https://www.mongodb.com/try/download/community)
- **Git** (optional) - [Download](https://git-scm.com/downloads)

## Step 1: Start MongoDB

### Windows:
1. Open MongoDB Compass or start MongoDB service
2. Or run from command line: `mongod`

### Linux/Mac:
```bash
# Start MongoDB service
sudo systemctl start mongod
# Or
mongod
```

MongoDB should be running on `mongodb://localhost:27017` (default port).

## Step 2: Set Up the Backend

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - **Windows (PowerShell):**
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **Windows (Command Prompt):**
     ```cmd
     venv\Scripts\activate.bat
     ```
   - **Linux/Mac:**
     ```bash
     source venv/bin/activate
     ```

4. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Create a `.env` file in the backend directory:**
   ```bash
   # Windows (PowerShell)
   Copy-Item .env.example .env
   
   # Linux/Mac
   cp .env.example .env
   ```

6. **Edit the `.env` file** (optional - defaults work for local development):
   ```env
   MONGODB_URI=mongodb://localhost:27017
   DATABASE_NAME=tourist_guide
   SECRET_KEY=your-secret-key-change-this-in-production
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

7. **Start the backend server:**
   ```bash
   uvicorn main:app --reload
   ```

   The backend will be available at `http://localhost:8000`
   
   - API Documentation (Swagger): `http://localhost:8000/docs`
   - Alternative Docs (ReDoc): `http://localhost:8000/redoc`

## Step 3: Set Up the Frontend

1. **Open a new terminal window** (keep the backend running)

2. **Navigate to the frontend directory:**
   ```bash
   cd frontend
   ```

3. **Install Node.js dependencies:**
   ```bash
   npm install
   ```

4. **Create a `.env` file in the frontend directory:**
   ```bash
   # Windows (PowerShell)
   Copy-Item .env.example .env
   
   # Linux/Mac
   cp .env.example .env
   ```

5. **The `.env` file should contain:**
   ```env
   REACT_APP_API_URL=http://localhost:8000
   ```

6. **Start the frontend development server:**
   ```bash
   npm start
   ```

   The frontend will automatically open in your browser at `http://localhost:3000`

## Step 4: Verify Everything is Working

1. **Backend Health Check:**
   - Visit: `http://localhost:8000/health`
   - Should return: `{"status": "healthy"}`

2. **Frontend:**
   - Should open automatically at `http://localhost:3000`
   - You should see the home page

3. **Test the Application:**
   - Click "Sign Up" to create an account
   - Login with your credentials
   - Explore the dashboard and features

## Troubleshooting

### Backend Issues:

**Problem:** `ModuleNotFoundError` or import errors
- **Solution:** Make sure you activated the virtual environment and installed all dependencies

**Problem:** MongoDB connection error
- **Solution:** 
  - Verify MongoDB is running: `mongosh` or `mongo` should connect
  - Check the MONGODB_URI in your `.env` file
  - Make sure MongoDB is accessible on port 27017

**Problem:** Port 8000 already in use
- **Solution:** Change the port: `uvicorn main:app --reload --port 8001`

### Frontend Issues:

**Problem:** `npm install` fails
- **Solution:** 
  - Try deleting `node_modules` and `package-lock.json`, then run `npm install` again
  - Make sure you have Node.js v16 or higher

**Problem:** Cannot connect to backend API
- **Solution:**
  - Verify backend is running on `http://localhost:8000`
  - Check the `REACT_APP_API_URL` in your `.env` file
  - Make sure CORS is properly configured (already done in the code)

**Problem:** Port 3000 already in use
- **Solution:** React will automatically ask to use a different port, or set `PORT=3001` in your `.env`

## Quick Start Commands Summary

### Terminal 1 (Backend):
```bash
cd backend
python -m venv venv
# Activate venv (see Step 2.3 for your OS)
pip install -r requirements.txt
# Create .env file (copy from .env.example)
uvicorn main:app --reload
```

### Terminal 2 (Frontend):
```bash
cd frontend
npm install
# Create .env file (copy from .env.example)
npm start
```

## Next Steps

- Explore the API documentation at `http://localhost:8000/docs`
- Create your first trip
- Get personalized recommendations
- Customize your profile and preferences

## Development Tips

- The backend uses `--reload` flag for auto-reloading on code changes
- The frontend uses React's hot-reload feature
- Check the browser console and terminal for any error messages
- Use the API documentation to test endpoints directly

## Production Deployment

For production deployment:
1. Set proper `SECRET_KEY` in backend `.env`
2. Use a production MongoDB instance
3. Build the frontend: `npm run build` in the frontend directory
4. Serve the built files using a web server (nginx, Apache, etc.)
5. Use a production ASGI server like Gunicorn with Uvicorn workers

