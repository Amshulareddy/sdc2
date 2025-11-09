# Tourist Plan Guide

An interactive web and mobile-based application designed to help travelers plan their trips efficiently. The application provides personalized recommendations for destinations, sightseeing spots, accommodations, and local restaurants based on user preferences, budget, and travel duration.

## Features

- 🗺️ **Personalized Recommendations**: Get tailored suggestions for destinations, attractions, hotels, and restaurants
- 📅 **Itinerary Planning**: Create and manage your travel itineraries
- 🗺️ **Interactive Maps**: View travel maps with marked attractions
- 🌤️ **Real-time Information**: Get weather updates and local events
- 🔗 **Booking Integration**: Direct links to book accommodations and activities
- 💡 **Travel Tips**: Access curated travel tips and reviews
- 💰 **Budget Management**: Plan trips according to your budget

## Tech Stack

- **Frontend**: React.js, React Router, Axios
- **Backend**: Python, FastAPI
- **Database**: MongoDB
- **Maps**: Integration ready for Google Maps/Mapbox
- **Weather API**: Integration ready for weather services

## Project Structure

```
tourist-guide-plan/
├── frontend/          # React.js frontend application
├── backend/           # FastAPI backend application
├── README.md          # Project documentation
└── .gitignore        # Git ignore file
```

## Prerequisites

- Node.js (v16 or higher)
- Python (v3.8 or higher)
- MongoDB (v4.4 or higher)
- npm or yarn

## Quick Start

**🚀 New to the project? Start here:** [QUICKSTART.md](./QUICKSTART.md) - Simple 5-step guide to get running!

**💻 Using VS Code?** 
- [VSCODE_TERMINAL.md](./VSCODE_TERMINAL.md) - **Quick terminal commands** (recommended!)
- [VSCODE_SETUP.md](./VSCODE_SETUP.md) - Complete VS Code setup guide

For detailed setup instructions and troubleshooting, see [SETUP.md](./SETUP.md)

### Prerequisites
- Node.js (v16+)
- Python (v3.8+)
- MongoDB (v4.4+)

### Quick Installation

**Backend:**
```bash
cd backend
python -m venv venv
# Activate venv: Windows: venv\Scripts\activate | Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
# Copy .env.example to .env and configure
uvicorn main:app --reload
```

**Frontend (in a new terminal):**
```bash
cd frontend
npm install
# Copy .env.example to .env
npm start
```

**Important:** Make sure MongoDB is running before starting the backend!

For complete setup instructions, troubleshooting, and more details, please refer to [SETUP.md](./SETUP.md).

## API Documentation

Once the backend is running, you can access the interactive API documentation at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Usage

1. Start MongoDB service
2. Start the backend server
3. Start the frontend development server
4. Open your browser and navigate to `http://localhost:3000`

## Features Implementation

### User Management
- User registration and authentication
- Profile management
- Preferences and settings

### Trip Planning
- Create new trips
- Add destinations and activities
- Manage itineraries
- Budget tracking

### Recommendations
- Destination recommendations based on preferences
- Accommodation suggestions
- Restaurant recommendations
- Activity suggestions

### Maps & Location
- Interactive maps
- Location search
- Route planning

### Weather & Events
- Weather forecasts for destinations
- Local events and festivals

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.

## Contact

For questions or support, please open an issue in the repository.

