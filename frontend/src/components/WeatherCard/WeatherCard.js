import React from 'react';
import { Thermometer, Droplets, Wind, Gauge } from 'lucide-react';

const WeatherCard = ({ weatherData, loading, compact = false }) => {
  if (loading) {
    return (
      <div className="card animate-pulse">
        <div className="h-40 bg-gray-200 dark:bg-gray-700 rounded"></div>
      </div>
    );
  }

  if (!weatherData) {
    return (
      <div className="card">
        <div className="flex items-center justify-center h-40 text-gray-500 dark:text-gray-400">
          <p>No weather data available</p>
        </div>
      </div>
    );
  }

  const { temperature, humidity, wind_speed, pressure, weather_condition } = weatherData;

  return (
    <div className={`card ${compact ? 'p-3' : ''}`}>
      <div className={`flex items-center justify-between ${compact ? 'mb-2' : 'mb-4'}`}>
        <h3 className={`${compact ? 'text-sm' : 'text-lg'} font-semibold text-gray-900 dark:text-white`}>Weather</h3>
        <span className={`text-sm text-gray-500 dark:text-gray-400 capitalize ${compact ? 'opacity-80' : ''}`}>{weather_condition}</span>
      </div>

      {compact ? (
        <div className="flex items-center justify-between">
          <div>
            <p className="text-xs text-gray-500 dark:text-gray-400">Temp</p>
            <p className="text-lg font-semibold text-gray-900 dark:text-white">{temperature}°C</p>
          </div>
          <div>
            <p className="text-xs text-gray-500 dark:text-gray-400">Humidity</p>
            <p className="text-lg font-semibold text-gray-900 dark:text-white">{humidity}%</p>
          </div>
          <div>
            <p className="text-xs text-gray-500 dark:text-gray-400">Wind</p>
            <p className="text-lg font-semibold text-gray-900 dark:text-white">{wind_speed} km/h</p>
          </div>
        </div>
      ) : (
        <div className="grid grid-cols-2 gap-4">
          <div className="flex items-center space-x-3">
            <div className="p-2 bg-primary-100 dark:bg-primary-900 rounded-lg">
              <Thermometer className="h-5 w-5 text-primary-600 dark:text-primary-400" />
            </div>
            <div>
              <p className="text-sm text-gray-600 dark:text-gray-300">Temperature</p>
              <p className="text-lg font-semibold text-gray-900 dark:text-white">{temperature}°C</p>
            </div>
          </div>

          <div className="flex items-center space-x-3">
            <div className="p-2 bg-blue-100 dark:bg-blue-900 rounded-lg">
              <Droplets className="h-5 w-5 text-blue-600 dark:text-blue-400" />
            </div>
            <div>
              <p className="text-sm text-gray-600 dark:text-gray-300">Humidity</p>
              <p className="text-lg font-semibold text-gray-900 dark:text-white">{humidity}%</p>
            </div>
          </div>

          <div className="flex items-center space-x-3">
            <div className="p-2 bg-green-100 dark:bg-green-900 rounded-lg">
              <Wind className="h-5 w-5 text-green-600 dark:text-green-400" />
            </div>
            <div>
              <p className="text-sm text-gray-600 dark:text-gray-300">Wind Speed</p>
              <p className="text-lg font-semibold text-gray-900 dark:text-white">{wind_speed} km/h</p>
            </div>
          </div>

          <div className="flex items-center space-x-3">
            <div className="p-2 bg-purple-100 dark:bg-purple-900 rounded-lg">
              <Gauge className="h-5 w-5 text-purple-600 dark:text-purple-400" />
            </div>
            <div>
              <p className="text-sm text-gray-600 dark:text-gray-300">Pressure</p>
              <p className="text-lg font-semibold text-gray-900 dark:text-white">{pressure} hPa</p>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default WeatherCard;
