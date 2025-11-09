import React from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import './Home.css';

const Home = () => {
  const { isAuthenticated } = useAuth();

  return (
    <div className="home">
      <section className="hero">
        <div className="container">
          <h1>Plan Your Perfect Trip</h1>
          <p className="hero-subtitle">
            Get personalized recommendations for destinations, accommodations, and restaurants
            based on your preferences, budget, and travel duration.
          </p>
          {!isAuthenticated && (
            <div className="hero-actions">
              <Link to="/register" className="btn btn-primary btn-large">
                Get Started
              </Link>
              <Link to="/login" className="btn btn-secondary btn-large">
                Sign In
              </Link>
            </div>
          )}
          {isAuthenticated && (
            <div className="hero-actions">
              <Link to="/dashboard" className="btn btn-primary btn-large">
                Go to Dashboard
              </Link>
            </div>
          )}
        </div>
      </section>

      <section className="features">
        <div className="container">
          <h2>Features</h2>
          <div className="grid grid-3">
            <div className="feature-card">
              <div className="feature-icon">🗺️</div>
              <h3>Personalized Recommendations</h3>
              <p>Get tailored suggestions based on your preferences and budget</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">📅</div>
              <h3>Itinerary Planning</h3>
              <p>Create and manage your travel itineraries with ease</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🌤️</div>
              <h3>Real-time Information</h3>
              <p>Get weather updates and local events for your destinations</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🔗</div>
              <h3>Booking Integration</h3>
              <p>Direct links to book accommodations and activities</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">💡</div>
              <h3>Travel Tips</h3>
              <p>Access curated travel tips and reviews from other travelers</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">💰</div>
              <h3>Budget Management</h3>
              <p>Plan trips according to your budget constraints</p>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Home;

