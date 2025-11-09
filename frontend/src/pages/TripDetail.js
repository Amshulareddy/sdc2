import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { tripsAPI } from '../services/api';
import { format } from 'date-fns';

const TripDetail = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [trip, setTrip] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchTrip();
  }, [id]);

  const fetchTrip = async () => {
    try {
      const response = await tripsAPI.getById(id);
      setTrip(response.data);
    } catch (err) {
      console.error('Failed to load trip:', err);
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

  if (!trip) {
    return (
      <div className="container">
        <div className="error">Trip not found</div>
      </div>
    );
  }

  return (
    <div className="container" style={{ padding: '40px 20px' }}>
      <button onClick={() => navigate('/trips')} className="btn btn-secondary mb-3">
        ← Back to Trips
      </button>
      <div className="card">
        <h1>{trip.title}</h1>
        {trip.description && <p style={{ marginBottom: '20px', color: '#6B7280' }}>{trip.description}</p>}
        <div style={{ marginBottom: '20px' }}>
          <p><strong>Destination:</strong> {trip.destination}</p>
          <p><strong>Start Date:</strong> {format(new Date(trip.start_date), 'MMMM dd, yyyy')}</p>
          <p><strong>End Date:</strong> {format(new Date(trip.end_date), 'MMMM dd, yyyy')}</p>
          {trip.budget && <p><strong>Budget:</strong> ${trip.budget}</p>}
        </div>
        {trip.activities && trip.activities.length > 0 && (
          <div>
            <h2>Activities</h2>
            <ul>
              {trip.activities.map((activity, index) => (
                <li key={index} style={{ marginBottom: '12px' }}>
                  <strong>{activity.name}</strong>
                  {activity.description && <p>{activity.description}</p>}
                  {activity.cost && <p>Cost: ${activity.cost}</p>}
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </div>
  );
};

export default TripDetail;

