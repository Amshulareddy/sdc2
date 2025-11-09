import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { tripsAPI } from '../services/api';
import { format } from 'date-fns';
import './Trips.css';

const Trips = () => {
  const [trips, setTrips] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchTrips();
  }, []);

  const fetchTrips = async () => {
    try {
      const response = await tripsAPI.getAll();
      setTrips(response.data);
    } catch (err) {
      setError('Failed to load trips');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="container">
        <div className="loading">
          <div className="spinner"></div>
        </div>
      </div>
    );
  }

  return (
    <div className="trips-page">
      <div className="container">
        <div className="page-header">
          <h1>My Trips</h1>
          <Link to="/trips/new" className="btn btn-primary">
            + Create New Trip
          </Link>
        </div>

        {error && <div className="error">{error}</div>}

        {trips.length === 0 ? (
          <div className="empty-state">
            <div className="empty-icon">🗺️</div>
            <h3>No trips yet</h3>
            <p>Start planning your first adventure!</p>
            <Link to="/recommendations" className="btn btn-primary">
              Get Recommendations
            </Link>
          </div>
        ) : (
          <div className="trips-grid">
            {trips.map((trip) => (
              <Link key={trip.id} to={`/trips/${trip.id}`} className="trip-card">
                <h3>{trip.title}</h3>
                <p className="trip-destination">📍 {trip.destination}</p>
                <p className="trip-dates">
                  {format(new Date(trip.start_date), 'MMM dd')} -{' '}
                  {format(new Date(trip.end_date), 'MMM dd, yyyy')}
                </p>
                {trip.budget && (
                  <p className="trip-budget">💰 Budget: ${trip.budget}</p>
                )}
              </Link>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default Trips;

