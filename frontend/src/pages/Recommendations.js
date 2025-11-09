import React, { useState } from 'react';
import { recommendationsAPI } from '../services/api';
import './Recommendations.css';

const Recommendations = () => {
  const [formData, setFormData] = useState({
    destination: '',
    budget: '',
    travel_duration: '',
    interests: [],
  });
  const [recommendations, setRecommendations] = useState(null);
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
    setLoading(true);
    setError('');

    try {
      const requestData = {
        destination: formData.destination || null,
        budget: formData.budget ? parseFloat(formData.budget) : null,
        travel_duration: formData.travel_duration ? parseInt(formData.travel_duration) : null,
        interests: formData.interests.filter(Boolean),
      };
      const response = await recommendationsAPI.getRecommendations(requestData);
      setRecommendations(response.data);
      
      // Check if all results are empty
      if (response.data.destinations.length === 0 && 
          response.data.accommodations.length === 0 && 
          response.data.restaurants.length === 0) {
        setError('No recommendations found. The database may be empty. Try adding some destinations, accommodations, or restaurants first.');
      }
    } catch (err) {
      console.error('Recommendations error:', err);
      const errorMsg = err.response?.data?.detail || err.response?.data?.message || err.message || 'Failed to get recommendations';
      setError(errorMsg);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="recommendations-page">
      <div className="container">
        <h1>Get Recommendations</h1>
        <p className="page-subtitle">Tell us about your travel preferences</p>

        <form onSubmit={handleSubmit} className="recommendations-form">
          <div className="form-group">
            <label className="form-label">Destination (City or Country)</label>
            <input
              type="text"
              name="destination"
              className="form-input"
              value={formData.destination}
              onChange={handleChange}
              placeholder="e.g., Paris, Tokyo, New York"
            />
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
            />
          </div>
          <div className="form-group">
            <label className="form-label">Travel Duration (days)</label>
            <input
              type="number"
              name="travel_duration"
              className="form-input"
              value={formData.travel_duration}
              onChange={handleChange}
              placeholder="e.g., 7"
            />
          </div>
          <button type="submit" className="btn btn-primary btn-block" disabled={loading}>
            {loading ? 'Getting recommendations...' : 'Get Recommendations'}
          </button>
        </form>

        {error && <div className="error">{error}</div>}

        {recommendations && (
          <div className="recommendations-results">
            {recommendations.destinations.length > 0 && (
              <section className="recommendations-section">
                <h2>Destinations</h2>
                <div className="grid grid-3">
                  {recommendations.destinations.map((dest) => (
                    <div key={dest.id} className="card">
                      <h3>{dest.name}</h3>
                      {dest.description && <p>{dest.description}</p>}
                      {dest.entry_fee && <p>Entry Fee: ${dest.entry_fee}</p>}
                    </div>
                  ))}
                </div>
              </section>
            )}

            {recommendations.accommodations.length > 0 && (
              <section className="recommendations-section">
                <h2>Accommodations</h2>
                <div className="grid grid-3">
                  {recommendations.accommodations.map((acc) => (
                    <div key={acc.id} className="card">
                      <h3>{acc.name}</h3>
                      {acc.price_per_night && <p>${acc.price_per_night}/night</p>}
                      {acc.type && <p>Type: {acc.type}</p>}
                    </div>
                  ))}
                </div>
              </section>
            )}

            {recommendations.restaurants.length > 0 && (
              <section className="recommendations-section">
                <h2>Restaurants</h2>
                <div className="grid grid-3">
                  {recommendations.restaurants.map((rest) => (
                    <div key={rest.id} className="card">
                      <h3>{rest.name}</h3>
                      {rest.cuisine_type && <p>Cuisine: {rest.cuisine_type}</p>}
                      {rest.price_range && <p>Price: {rest.price_range}</p>}
                    </div>
                  ))}
                </div>
              </section>
            )}

            {recommendations.destinations.length === 0 &&
              recommendations.accommodations.length === 0 &&
              recommendations.restaurants.length === 0 && (
                <div className="empty-state">
                  <p>No recommendations found. Try adjusting your search criteria.</p>
                </div>
              )}
          </div>
        )}
      </div>
    </div>
  );
};

export default Recommendations;

