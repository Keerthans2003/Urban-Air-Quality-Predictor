import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor
api.interceptors.request.use(
  (config) => {
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor
api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', error);
    return Promise.reject(error);
  }
);

export const aqiAPI = {
  getCurrentAQI: (city) => api.get('/api/aqi/current', { params: { city } }),
  getHistoricalAQI: (city, days = 30) => 
    api.get('/api/aqi/historical', { params: { city, days } }),
  getAQIPrediction: (city, days = 7) => 
    api.get('/api/aqi/predict', { params: { city, days } }),
};

export const weatherAPI = {
  getWeather: (city) => api.get('/api/weather', { params: { city } }),
};

export const healthAPI = {
  getHealthAdvice: (aqi) => api.get('/api/health/advice', { params: { aqi } }),
  getHealthAdviceByCategory: (category) => 
    api.get('/api/health/advice', { params: { category } }),
};

export const alertsAPI = {
  getAlerts: (city) => api.get('/api/alerts', { params: { city } }),
};

export const citiesAPI = {
  getAllCities: () => api.get('/api/cities'),
};

export default api;
