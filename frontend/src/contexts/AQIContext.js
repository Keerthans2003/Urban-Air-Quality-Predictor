import React, { createContext, useContext, useState, useCallback, useEffect } from 'react';
import { aqiAPI, weatherAPI, alertsAPI, citiesAPI } from '../services/api';

const AQIContext = createContext();

export const useAQI = () => {
  const context = useContext(AQIContext);
  if (!context) {
    throw new Error('useAQI must be used within an AQIProvider');
  }
  return context;
};

export const AQIProvider = ({ children }) => {
  const [selectedCity, setSelectedCity] = useState('');
  const [currentAQI, setCurrentAQI] = useState(null);
  const [weather, setWeather] = useState(null);
  const [historicalData, setHistoricalData] = useState([]);
  const [predictions, setPredictions] = useState([]);
  const [alerts, setAlerts] = useState([]);
  const [cities, setCities] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  

  const fetchCurrentAQI = useCallback(async (city) => {
    if (!city) return;
    
    setLoading(true);
    setError(null);
    
    try {
      const response = await aqiAPI.getCurrentAQI(city);
      if (response.data.success) {
        setCurrentAQI(response.data.data);
      } else {
        setError(response.data.error || 'Failed to fetch AQI data');
      }
    } catch (err) {
      setError('Failed to fetch AQI data. Please try again.');
      console.error('Error fetching current AQI:', err);
    } finally {
      setLoading(false);
    }
  }, []);

  const fetchWeather = useCallback(async (city) => {
    if (!city) return;
    
    setLoading(true);
    setError(null);
    
    try {
      const response = await weatherAPI.getWeather(city);
      if (response.data.success) {
        setWeather(response.data.data.weather || response.data.data);
      } else {
        setError(response.data.error || 'Failed to fetch weather data');
      }
    } catch (err) {
      setError('Failed to fetch weather data. Please try again.');
      console.error('Error fetching weather:', err);
    } finally {
      setLoading(false);
    }
  }, []);

  const fetchHistoricalData = useCallback(async (city, days = 30) => {
    if (!city) return;
    
    setLoading(true);
    setError(null);
    
    try {
      const response = await aqiAPI.getHistoricalAQI(city, days);
      if (response.data.success) {
        setHistoricalData(response.data.data.history || []);
      } else {
        setError(response.data.error || 'Failed to fetch historical data');
      }
    } catch (err) {
      setError('Failed to fetch historical data. Please try again.');
      console.error('Error fetching historical data:', err);
    } finally {
      setLoading(false);
    }
  }, []);

  const fetchPredictions = useCallback(async (city, days = 7) => {
    if (!city) return;
    
    setLoading(true);
    setError(null);
    
    try {
      const response = await aqiAPI.getAQIPrediction(city, days);
      if (response.data.success) {
        setPredictions(response.data.data.predictions || []);
      } else {
        setError(response.data.error || 'Failed to fetch predictions');
      }
    } catch (err) {
      setError('Failed to fetch predictions. Please try again.');
      console.error('Error fetching predictions:', err);
    } finally {
      setLoading(false);
    }
  }, []);

  const fetchAlerts = useCallback(async (city) => {
    if (!city) return;
    
    setLoading(true);
    setError(null);
    
    try {
      const response = await alertsAPI.getAlerts(city);
      if (response.data.success) {
        setAlerts(response.data.data.alerts || []);
      } else {
        setError(response.data.error || 'Failed to fetch alerts');
      }
    } catch (err) {
      setError('Failed to fetch alerts. Please try again.');
      console.error('Error fetching alerts:', err);
    } finally {
      setLoading(false);
    }
  }, []);

  const fetchAllData = useCallback(async (city) => {
    if (!city) return;
    
    setSelectedCity(city);
    await Promise.all([
      fetchCurrentAQI(city),
      fetchWeather(city),
      fetchHistoricalData(city, 30),
      fetchAlerts(city)
    ]);
  }, [fetchCurrentAQI, fetchWeather, fetchHistoricalData, fetchAlerts]);

  // Fetch cities from backend on mount
  useEffect(() => {
    const fetchCities = async () => {
      try {
        const response = await citiesAPI.getAllCities();
        if (response.data.success && response.data.data) {
          const cityList = response.data.data.map(city => city.name);
          setCities(cityList);
          // Auto-select first city if not already selected (use setter to avoid depending on selectedCity)
          if (cityList.length > 0) {
            setSelectedCity(prev => prev || cityList[0]);
          }
        }
      } catch (err) {
        console.error('Error fetching cities:', err);
        setCities([]);
      }
    };
    fetchCities();
  }, []);

  // Auto-fetch data when city changes
  useEffect(() => {
    if (selectedCity) {
      const loadData = async () => {
        setLoading(true);
        setError(null);
        try {
          await Promise.all([
            fetchCurrentAQI(selectedCity),
            fetchWeather(selectedCity),
            fetchHistoricalData(selectedCity, 30),
            fetchAlerts(selectedCity)
          ]);
        } catch (err) {
          console.error('Error loading city data:', err);
        } finally {
          setLoading(false);
        }
      };
      loadData();
    }
  }, [selectedCity, fetchCurrentAQI, fetchWeather, fetchHistoricalData, fetchAlerts]);

  const value = {
    selectedCity,
    setSelectedCity,
    currentAQI,
    weather,
    historicalData,
    predictions,
    alerts,
    loading,
    error,
    cities,
    fetchCurrentAQI,
    fetchWeather,
    fetchHistoricalData,
    fetchPredictions,
    fetchAlerts,
    fetchAllData,
    setError,
  };

  return <AQIContext.Provider value={value}>{children}</AQIContext.Provider>;
};
