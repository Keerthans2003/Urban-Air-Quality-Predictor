import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { useAQI } from '../contexts/AQIContext';
import AQICard from '../components/AQICard/AQICard';
import WeatherCard from '../components/WeatherCard/WeatherCard';
import Chart from '../components/Chart/Chart';
import LoadingSpinner from '../components/LoadingSpinner/LoadingSpinner';
import ErrorMessage from '../components/ErrorMessage/ErrorMessage';
import { healthAPI } from '../services/api';

const CityDetails = () => {
  const { cityName } = useParams();
  const {
    currentAQI,
    weather,
    historicalData,
    loading,
    error,
    fetchCurrentAQI,
    fetchWeather,
    fetchHistoricalData,
    
  } = useAQI();

  // Helper to read AQI value and pollutant fields from either old or new payload shape
  const getAqiValue = (payload) => {
    if (!payload) return null;
    // payload could be { aqi: number, pm25, ... } or { aqi: { aqi_value, pm25, ... }, city: {...} }
    if (typeof payload.aqi === 'number') return payload.aqi;
    if (payload.aqi && typeof payload.aqi.aqi_value === 'number') return payload.aqi.aqi_value;
    if (payload.aqi && typeof payload.aqi === 'object' && payload.aqi !== null && payload.aqi.aqi_value) return payload.aqi.aqi_value;
    return null;
  };

  const getPollutant = (name) => {
    if (!currentAQI) return null;
    return currentAQI[name] ?? (currentAQI.aqi && currentAQI.aqi[name]) ?? (currentAQI.aqi && currentAQI.aqi[name]);
  };

  const [chartData, setChartData] = useState(null);
  const [healthAdvice, setHealthAdvice] = useState(null);

  useEffect(() => {
    if (cityName) {
      fetchCurrentAQI(cityName);
      fetchWeather(cityName);
      fetchHistoricalData(cityName, 60);
    }
  }, [cityName, fetchCurrentAQI, fetchWeather, fetchHistoricalData]);

  useEffect(() => {
    if (currentAQI) {
      const aqiVal = getAqiValue(currentAQI);
      healthAPI.getHealthAdvice(aqiVal)
        .then(response => {
          if (response.data.success) {
            setHealthAdvice(response.data.data);
          }
        })
        .catch(err => console.error('Error fetching health advice:', err));
    }
  }, [currentAQI]);

  useEffect(() => {
    if (historicalData.length > 0) {
      const labels = historicalData.map(item => 
        new Date(item.timestamp).toLocaleDateString()
      );
      const aqiValues = historicalData.map(item => item.aqi_value);
      const pm25Values = historicalData.map(item => item.pm25 || 0);
      const pm10Values = historicalData.map(item => item.pm10 || 0);

      setChartData({
        labels,
        datasets: [
          {
            label: 'AQI',
            data: aqiValues,
            borderColor: 'rgb(14, 165, 233)',
            backgroundColor: 'rgba(14, 165, 233, 0.1)',
            fill: true,
            tension: 0.4,
            yAxisID: 'y'
          },
          {
            label: 'PM2.5',
            data: pm25Values,
            borderColor: 'rgb(139, 92, 246)',
            backgroundColor: 'rgba(139, 92, 246, 0.1)',
            fill: false,
            tension: 0.4,
            yAxisID: 'y1'
          },
          {
            label: 'PM10',
            data: pm10Values,
            borderColor: 'rgb(236, 72, 153)',
            backgroundColor: 'rgba(236, 72, 153, 0.1)',
            fill: false,
            tension: 0.4,
            yAxisID: 'y1'
          }
        ]
      });
    }
  }, [historicalData]);

  const handleRetry = () => {
    if (cityName) {
      fetchCurrentAQI(cityName);
      fetchWeather(cityName);
      fetchHistoricalData(cityName, 60);
    }
  };

  const chartOptions = {
    scales: {
      y: {
        type: 'linear',
        display: true,
        position: 'left',
        title: {
          display: true,
          text: 'AQI'
        }
      },
      y1: {
        type: 'linear',
        display: true,
        position: 'right',
        title: {
          display: true,
          text: 'PM (µg/m³)'
        },
        grid: {
          drawOnChartArea: false
        }
      }
    }
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
          {cityName}
        </h1>
        <p className="text-gray-600 dark:text-gray-300 mt-1">
          Detailed air quality analysis
        </p>
      </div>

      {error && (
        <ErrorMessage message={error} onRetry={handleRetry} />
      )}

      {loading ? (
        <div className="flex justify-center py-12">
          <LoadingSpinner size="lg" />
        </div>
      ) : (
        <>
          {/* Main Cards */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <AQICard aqiData={currentAQI} loading={loading} />
            <WeatherCard weatherData={weather} loading={loading} />
          </div>

          {/* Health Advice */}
          {healthAdvice && (
            <div className="card">
              <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
                Health Recommendations
              </h3>
              <div className="space-y-4">
                <div className="flex items-start space-x-3">
                  <div
                    className="w-4 h-4 rounded-full mt-1 flex-shrink-0"
                    style={{ backgroundColor: healthAdvice.color }}
                  />
                  <div>
                    <p className="font-medium text-gray-900 dark:text-white">
                      {healthAdvice.category}
                    </p>
                    <p className="text-sm text-gray-600 dark:text-gray-300 mt-1">
                      {healthAdvice.description}
                    </p>
                  </div>
                </div>
                <div>
                  <p className="font-medium text-gray-900 dark:text-white mb-2">
                    Recommendations:
                  </p>
                  <ul className="list-disc list-inside space-y-1 text-sm text-gray-600 dark:text-gray-300">
                    {healthAdvice.recommendations.map((rec, index) => (
                      <li key={index}>{rec}</li>
                    ))}
                  </ul>
                </div>
                {healthAdvice.sensitive_groups && healthAdvice.sensitive_groups.length > 0 && (
                  <div>
                    <p className="font-medium text-gray-900 dark:text-white mb-2">
                      Sensitive Groups:
                    </p>
                    <ul className="list-disc list-inside space-y-1 text-sm text-gray-600 dark:text-gray-300">
                      {healthAdvice.sensitive_groups.map((group, index) => (
                        <li key={index}>{group}</li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>
            </div>
          )}

          {/* Historical Chart */}
          {chartData && (
            <div className="card">
              <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
                60-Day Historical Trends
              </h3>
              <Chart type="line" data={chartData} options={chartOptions} height={350} />
            </div>
          )}

          {/* Detailed Pollutant Information */}
          {currentAQI && (
            <div className="card">
              <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
                Pollutant Details
              </h3>
              <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
                {getPollutant('pm25') && (
                  <div className="text-center p-4 bg-gray-50 dark:bg-gray-700 rounded-lg">
                    <p className="text-sm text-gray-600 dark:text-gray-300">PM2.5</p>
                    <p className="text-xl font-bold text-gray-900 dark:text-white mt-1">
                      {getPollutant('pm25').toFixed(1)}
                    </p>
                    <p className="text-xs text-gray-500 dark:text-gray-400">µg/m³</p>
                  </div>
                )}
                {getPollutant('pm10') && (
                  <div className="text-center p-4 bg-gray-50 dark:bg-gray-700 rounded-lg">
                    <p className="text-sm text-gray-600 dark:text-gray-300">PM10</p>
                    <p className="text-xl font-bold text-gray-900 dark:text-white mt-1">
                      {getPollutant('pm10').toFixed(1)}
                    </p>
                    <p className="text-xs text-gray-500 dark:text-gray-400">µg/m³</p>
                  </div>
                )}
                {getPollutant('co') && (
                  <div className="text-center p-4 bg-gray-50 dark:bg-gray-700 rounded-lg">
                    <p className="text-sm text-gray-600 dark:text-gray-300">CO</p>
                    <p className="text-xl font-bold text-gray-900 dark:text-white mt-1">
                      {getPollutant('co').toFixed(1)}
                    </p>
                    <p className="text-xs text-gray-500 dark:text-gray-400">mg/m³</p>
                  </div>
                )}
                {getPollutant('no2') && (
                  <div className="text-center p-4 bg-gray-50 dark:bg-gray-700 rounded-lg">
                    <p className="text-sm text-gray-600 dark:text-gray-300">NO₂</p>
                    <p className="text-xl font-bold text-gray-900 dark:text-white mt-1">
                      {getPollutant('no2').toFixed(1)}
                    </p>
                    <p className="text-xs text-gray-500 dark:text-gray-400">µg/m³</p>
                  </div>
                )}
                {getPollutant('so2') && (
                  <div className="text-center p-4 bg-gray-50 dark:bg-gray-700 rounded-lg">
                    <p className="text-sm text-gray-600 dark:text-gray-300">SO₂</p>
                    <p className="text-xl font-bold text-gray-900 dark:text-white mt-1">
                      {getPollutant('so2').toFixed(1)}
                    </p>
                    <p className="text-xs text-gray-500 dark:text-gray-400">µg/m³</p>
                  </div>
                )}
                {getPollutant('o3') && (
                  <div className="text-center p-4 bg-gray-50 dark:bg-gray-700 rounded-lg">
                    <p className="text-sm text-gray-600 dark:text-gray-300">O₃</p>
                    <p className="text-xl font-bold text-gray-900 dark:text-white mt-1">
                      {getPollutant('o3').toFixed(1)}
                    </p>
                    <p className="text-xs text-gray-500 dark:text-gray-400">µg/m³</p>
                  </div>
                )}
              </div>
            </div>
          )}
        </>
      )}
    </div>
  );
};

export default CityDetails;
