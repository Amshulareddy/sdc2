import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests if available
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Handle token expiration and network errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    // Log network errors for debugging
    if (error.code === 'ERR_NETWORK' || error.message === 'Network Error') {
      console.error('Network Error: Cannot connect to backend at', API_URL);
      console.error('Make sure backend is running on http://localhost:8000');
    }
    
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  register: (data) => api.post('/api/users/register', data),
  login: (data) => api.post('/api/users/login', data),
  getCurrentUser: () => api.get('/api/users/me'),
  updateUser: (data) => api.put('/api/users/me', data),
};

// Trips API
export const tripsAPI = {
  getAll: () => api.get('/api/trips/'),
  getById: (id) => api.get(`/api/trips/${id}`),
  create: (data) => api.post('/api/trips/', data),
  update: (id, data) => api.put(`/api/trips/${id}`, data),
  delete: (id) => api.delete(`/api/trips/${id}`),
};

// Destinations API
export const destinationsAPI = {
  getAll: (params) => api.get('/api/destinations/', { params }),
  getById: (id) => api.get(`/api/destinations/${id}`),
};

// Accommodations API
export const accommodationsAPI = {
  getAll: (params) => api.get('/api/accommodations/', { params }),
  getById: (id) => api.get(`/api/accommodations/${id}`),
};

// Restaurants API
export const restaurantsAPI = {
  getAll: (params) => api.get('/api/restaurants/', { params }),
  getById: (id) => api.get(`/api/restaurants/${id}`),
};

// Recommendations API
export const recommendationsAPI = {
  getRecommendations: (data) => api.post('/api/recommendations/', data),
  getDestinationRecommendations: (params) => api.get('/api/recommendations/destinations', { params }),
};

export default api;

