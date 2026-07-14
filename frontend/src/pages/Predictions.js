import React, { useEffect, useState } from 'react';
import { useAQI } from '../contexts/AQIContext';
import CitySelector from '../components/CitySelector/CitySelector';
import Chart from '../components/Chart/Chart';
import LoadingSpinner from '../components/LoadingSpinner/LoadingSpinner';
import ErrorMessage from '../components/ErrorMessage/ErrorMessage';

const Predictions = () => {
  const {
    selectedCity,
    setSelectedCity,
    predictions,
    loading,
    error,
    cities,
    fetchPredictions,
    setError
  } = useAQI();

  const [chartData, setChartData] = useState(null);
  const [days, setDays] = useState(7);

  useEffect(() => {
    if (selectedCity) {
      fetchPredictions(selectedCity, days);
    }
  }, [selectedCity, days, fetchPredictions]);

  useEffect(() => {
    if (predictions.length > 0) {
      const labels = predictions.map(pred => pred.date);
      const aqiValues = predictions.map(pred => pred.predicted_aqi);

      setChartData({
        labels,
        datasets: [
          {
            label: 'Predicted AQI',
            data: aqiValues,
            borderColor: 'rgb(14, 165, 233)',
            backgroundColor: 'rgba(14, 165, 233, 0.1)',
            fill: true,
            tension: 0.4,
            borderDash: [5, 5]
          }
        ]
      });
    }
  }, [predictions]);

  const handleCityChange = (city) => {
    setSelectedCity(city);
    setError(null);
  };

  const handleRetry = () => {
    if (selectedCity) {
      fetchPredictions(selectedCity, days);
    }
  };

  const getAQICategoryColor = (category) => {
    const colors = {
      'Good': '#00E400',
      'Moderate': '#FFFF00',
      'Unhealthy for Sensitive Groups': '#FF7E00',
      'Unhealthy': '#FF0000',
      'Very Unhealthy': '#8F3F97',
      'Hazardous': '#7E0023',
    };
    return colors[category] || '#9CA3AF';
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
        <div>
          <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
            AQI Predictions
          </h1>
          <p className="text-gray-600 dark:text-gray-300 mt-1">
            AI-powered air quality forecasts
          </p>
        </div>
        <div className="flex items-center space-x-4">
          <CitySelector
            selectedCity={selectedCity}
            onCityChange={handleCityChange}
            cities={cities}
          />
          <select
            value={days}
            onChange={(e) => setDays(parseInt(e.target.value))}
            className="input-field w-32"
          >
            <option value={7}>7 Days</option>
            <option value={14}>14 Days</option>
            <option value={30}>30 Days</option>
          </select>
        </div>
      </div>

      {error && (
        <ErrorMessage message={error} onRetry={handleRetry} />
      )}

      {loading && selectedCity ? (
        <div className="flex justify-center py-12">
          <LoadingSpinner size="lg" />
        </div>
      ) : selectedCity ? (
        <>
          {/* Prediction Chart */}
          {chartData && (
            <div className="card">
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-lg font-semibold text-gray-900 dark:text-white">
                  {days}-Day AQI Forecast for {selectedCity}
                </h3>
                <div className="flex items-center space-x-2">
                  <div className="w-3 h-3 rounded-full bg-primary-600"></div>
                  <span className="text-sm text-gray-600 dark:text-gray-300">Predicted</span>
                </div>
              </div>
              <Chart type="line" data={chartData} height={350} />
            </div>
          )}

          {/* Prediction Cards */}
          {predictions.length > 0 && (
            <div className="card">
              <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
                Daily Predictions
              </h3>
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
                {predictions.map((prediction, index) => (
                  <div
                    key={index}
                    className="p-4 bg-gray-50 dark:bg-gray-700 rounded-lg border-l-4"
                    style={{ borderColor: getAQICategoryColor(prediction.category) }}
                  >
                    <p className="text-sm text-gray-600 dark:text-gray-300">
                      {prediction.date}
                    </p>
                    <p className="text-2xl font-bold text-gray-900 dark:text-white mt-1">
                      {prediction.predicted_aqi.toFixed(0)}
                    </p>
                    <div className="flex items-center justify-between mt-2">
                      <span
                        className="text-xs font-medium px-2 py-1 rounded"
                        style={{
                          backgroundColor: getAQICategoryColor(prediction.category),
                          color: prediction.category === 'Moderate' ? '#000' : '#fff'
                        }}
                      >
                        {prediction.category}
                      </span>
                      <span className="text-xs text-gray-500 dark:text-gray-400">
                        {Math.round(prediction.confidence * 100)}% confidence
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Model Information */}
          <div className="card">
            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
              About the Predictions
            </h3>
            <div className="space-y-4 text-sm text-gray-600 dark:text-gray-300">
              <p>
                These predictions are generated using machine learning models trained on historical air quality data.
                The models consider various factors including:
              </p>
              <ul className="list-disc list-inside space-y-2">
                <li>Historical AQI trends</li>
                <li>Weather patterns (temperature, humidity, wind)</li>
                <li>Pollutant concentrations</li>
                <li>Seasonal variations</li>
              </ul>
              <div className="bg-blue-50 dark:bg-blue-900/20 p-4 rounded-lg">
                <p className="font-medium text-blue-900 dark:text-blue-200">
                  Note:
                </p>
                <p className="text-blue-800 dark:text-blue-300 mt-1">
                  These are statistical predictions and should be used for reference only.
                  Actual air quality may vary due to unforeseen events and changing conditions.
                </p>
              </div>
            </div>
          </div>
        </>
      ) : (
        <div className="card text-center py-12">
          <div className="max-w-md mx-auto">
            <div className="text-gray-400 dark:text-gray-500 mb-4">
              <svg className="w-16 h-16 mx-auto" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
              </svg>
            </div>
            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-2">
              Select a City for Predictions
            </h3>
            <p className="text-gray-600 dark:text-gray-300">
              Choose a city to view AI-powered air quality forecasts for the next {days} days.
            </p>
          </div>
        </div>
      )}
    </div>
  );
};

export default Predictions;
