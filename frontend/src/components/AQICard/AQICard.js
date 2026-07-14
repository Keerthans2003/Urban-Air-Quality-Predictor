import React from 'react';
import { Wind, AlertTriangle } from 'lucide-react';

const AQICard = ({ aqiData, loading, compact = false }) => {
  if (loading) {
    return (
      <div className="card animate-pulse">
        <div className="h-32 bg-gray-200 dark:bg-gray-700 rounded"></div>
      </div>
    );
  }

  if (!aqiData) {
    return (
      <div className="card">
        <div className="flex items-center justify-center h-32 text-gray-500 dark:text-gray-400">
          <p>Select a city to view AQI data</p>
        </div>
      </div>
    );
  }

  // Handle different response structures
  const aqiValue = aqiData.aqi?.aqi_value || aqiData.aqi || aqiData.aqi_value;
  const categoryData = aqiData.category || aqiData.aqi?.category || {};
  const dataSource = aqiData.source || aqiData.data_source || 'Unknown';
  const timestamp = aqiData.timestamp || aqiData.aqi?.timestamp;
  
  // CPCB AQI Categories
  const categoryColors = {
    'Good': 'bg-green-500',
    'Satisfactory': 'bg-yellow-400',
    'Moderate': 'bg-orange-500',
    'Poor': 'bg-red-500',
    'Very Poor': 'bg-purple-600',
    'Severe': 'bg-red-900',
    // Legacy category names for backward compatibility
    'Unhealthy for Sensitive Groups': 'bg-orange-400',
    'Unhealthy': 'bg-red-500',
    'Very Unhealthy': 'bg-purple-600',
    'Hazardous': 'bg-red-900'
  };

  const bgColor = categoryColors[categoryData.name] || 'bg-gray-500';

  // Format timestamp
  const formatTimestamp = (ts) => {
    if (!ts) return 'Unknown';
    try {
      const date = new Date(ts);
      return date.toLocaleString();
    } catch {
      return 'Unknown';
    }
  };

  return (
    <div className={`card ${compact ? 'p-3' : ''}`}>
      <div className={`flex items-center justify-between ${compact ? 'mb-2' : 'mb-4'}`}>
        <h3 className={`${compact ? 'text-sm' : 'text-lg'} font-semibold text-gray-900 dark:text-white`}>
          {compact ? 'AQI' : 'Air Quality Index'}
        </h3>
        <Wind className={`${compact ? 'h-5 w-5' : 'h-6 w-6'} text-primary-600`} />
      </div>

      <div className="flex items-center justify-center">
        <div className={`${bgColor} text-white rounded-full ${compact ? 'w-20 h-20' : 'w-32 h-32'} flex flex-col items-center justify-center shadow-lg`}>
          <span className={`${compact ? 'text-2xl' : 'text-4xl'} font-bold`}>{aqiValue}</span>
          <span className={`${compact ? 'text-xs mt-1' : 'text-xs mt-1 text-center px-2'}`}>{categoryData.name}</span>
        </div>
      </div>

      {!compact && (
        <>
          <div className="mt-4 text-center">
            <p className="text-sm text-gray-600 dark:text-gray-300">
              {categoryData.description}
            </p>
          </div>

          {aqiValue > 100 && (
            <div className="mt-4 flex items-center justify-center text-amber-600 dark:text-amber-400">
              <AlertTriangle className="h-4 w-4 mr-2" />
              <span className="text-sm font-medium">Air quality is unhealthy. Take precautions.</span>
            </div>
          )}

          {/* Source and Timestamp */}
          <div className="mt-4 pt-4 border-t border-gray-200 dark:border-gray-700">
            <div className="flex justify-between text-xs text-gray-500 dark:text-gray-400">
              <span>
                <strong>Source:</strong> {dataSource}
              </span>
              <span>
                <strong>Updated:</strong> {formatTimestamp(timestamp)}
              </span>
            </div>
          </div>
        </>
      )}
    </div>
  );
};

export default AQICard;
