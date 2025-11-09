import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { tripsAPI } from '../services/api';
import './NewTrip.css';

const NewTrip = () => {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    destination: '',
    start_date: '',
    end_date: '',
    budget: '',
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      // Format dates properly for backend (ISO format with time)
      const startDate = formData.start_date ? `${formData.start_date}T00:00:00` : null;
      const endDate = formData.end_date ? `${formData.end_date}T23:59:59` : null;
      
      const tripData = {
        title: formData.title,
        description: formData.description || null,
        destination: formData.destination,
        start_date: startDate,
        end_date: endDate,
        budget: formData.budget ? parseFloat(formData.budget) : null,
        activities: [],
      };
      const response = await tripsAPI.create(tripData);
      navigate(`/trips/${response.data.id}`);
    } catch (err) {
      console.error('Create trip error:', err);
      // Handle Pydantic validation errors
      let errorMessage = 'Failed to create trip';
      if (err.response?.data) {
        if (err.response.data.detail) {
          // If detail is an array (validation errors), format it
          if (Array.isArray(err.response.data.detail)) {
            errorMessage = err.response.data.detail
              .map((e) => `${e.loc?.join('.')}: ${e.msg}`)
              .join(', ');
          } else {
            errorMessage = err.response.data.detail;
          }
        } else if (err.response.data.message) {
          errorMessage = err.response.data.message;
        }
      } else if (err.message) {
        errorMessage = err.message;
      }
      setError(errorMessage);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="new-trip-page">
      <div className="container">
        <button onClick={() => navigate('/trips')} className="btn btn-secondary mb-3">
          ← Back to Trips
        </button>
        <div className="card">
          <h1>Create New Trip</h1>
          {error && <div className="error">{error}</div>}
          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label className="form-label">Trip Title *</label>
              <input
                type="text"
                name="title"
                className="form-input"
                value={formData.title}
                onChange={handleChange}
                placeholder="e.g., Summer Vacation in Paris"
                required
              />
            </div>
            <div className="form-group">
              <label className="form-label">Description</label>
              <textarea
                name="description"
                className="form-textarea"
                value={formData.description}
                onChange={handleChange}
                placeholder="Tell us about your trip..."
              />
            </div>
            <div className="form-group">
              <label className="form-label">Destination *</label>
              <input
                type="text"
                name="destination"
                className="form-input"
                value={formData.destination}
                onChange={handleChange}
                placeholder="e.g., Paris, France"
                required
              />
            </div>
            <div className="form-row">
              <div className="form-group">
                <label className="form-label">Start Date *</label>
                <input
                  type="date"
                  name="start_date"
                  className="form-input"
                  value={formData.start_date}
                  onChange={handleChange}
                  required
                />
              </div>
              <div className="form-group">
                <label className="form-label">End Date *</label>
                <input
                  type="date"
                  name="end_date"
                  className="form-input"
                  value={formData.end_date}
                  onChange={handleChange}
                  required
                />
              </div>
            </div>
            <div className="form-group">
              <label className="form-label">Budget ($)</label>
              <input
                type="number"
                name="budget"
                className="form-input"
                value={formData.budget}
                onChange={handleChange}
                placeholder="e.g., 2000"
                min="0"
                step="0.01"
              />
            </div>
            <div className="form-actions">
              <button type="button" onClick={() => navigate('/trips')} className="btn btn-secondary">
                Cancel
              </button>
              <button type="submit" className="btn btn-primary" disabled={loading}>
                {loading ? 'Creating...' : 'Create Trip'}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
};

export default NewTrip;

