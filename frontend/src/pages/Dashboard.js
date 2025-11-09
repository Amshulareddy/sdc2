import React from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import './Dashboard.css';

const Dashboard = () => {
  const { user } = useAuth();

  return (
    <div className="dashboard">
      <div className="container">
        <h1>Welcome back, {user?.username || 'Traveler'}!</h1>
        <p className="dashboard-subtitle">Plan your next adventure</p>

        <div className="dashboard-actions">
          <Link to="/trips" className="dashboard-card">
            <div className="dashboard-icon">📅</div>
            <h3>My Trips</h3>
            <p>View and manage your travel itineraries</p>
          </Link>
          <Link to="/recommendations" className="dashboard-card">
            <div className="dashboard-icon">✨</div>
            <h3>Get Recommendations</h3>
            <p>Discover personalized travel suggestions</p>
          </Link>
          <Link to="/profile" className="dashboard-card">
            <div className="dashboard-icon">👤</div>
            <h3>Profile Settings</h3>
            <p>Update your preferences and account</p>
          </Link>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;

