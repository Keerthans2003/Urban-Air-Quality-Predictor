import React, { useEffect, useState } from 'react';
import { useAQI } from '../contexts/AQIContext';
import CitySelector from '../components/CitySelector/CitySelector';
import Chart from '../components/Chart/Chart';
import LoadingSpinner from '../components/LoadingSpinner/LoadingSpinner';
import ErrorMessage from '../components/ErrorMessage/ErrorMessage';
import { Link } from 'react-router-dom';

const Dashboard = () => {
  const {
    selectedCity,
    setSelectedCity,
    currentAQI,
    weather,
    historicalData,
    loading,
    error,
    cities,
    fetchAllData,
    setError
  } = useAQI();

  const [chartData, setChartData] = useState(null);
  const [activeTab, setActiveTab] = useState('AQI');

  useEffect(() => {
    if (selectedCity) {
      fetchAllData(selectedCity);
    }
  }, [selectedCity, fetchAllData]);

  useEffect(() => {
    if (historicalData.length > 0) {
      const labels = historicalData.map(item => 
        new Date(item.timestamp).toLocaleDateString()
      );
      const aqiValues = historicalData.map(item => item.aqi_value);

      setChartData({
        labels,
        datasets: [
          {
            label: 'AQI',
            data: aqiValues,
            borderColor: 'rgb(14, 165, 233)',
            backgroundColor: 'rgba(14, 165, 233, 0.1)',
            fill: true,
            tension: 0.4
          }
        ]
      });
    }
  }, [historicalData]);

  const pollutantKeys = {
    'PM2.5': 'pm25',
    'PM10': 'pm10',
    'CO': 'co',
    'SO2': 'so2',
    'NO2': 'no2',
    'O3': 'o3'
  };

  const getMetricValue = (tab, data) => {
    if (!data) return '—';

    if (tab === 'AQI') {
      return data.aqi ?? '—';
    }

    if (tab === 'Weather') {
      return `${data.temperature ?? '—'}°C`;
    }

    const key = pollutantKeys[tab];
    const value = data[key];

    return value != null ? (tab === 'CO' ? value.toFixed(2) : value.toFixed(1)) : '—';
  };

  const getSummaryCards = () => {
    if (activeTab === 'Weather') {
      return [
        { title: 'Temperature', value: weather?.temperature ?? '—', unit: '°C' },
        { title: 'Humidity', value: weather?.humidity ?? '—', unit: '%' },
        { title: 'Wind Speed', value: weather?.wind_speed ?? '—', unit: 'km/h' }
      ];
    }

    if (activeTab === 'AQI') {
      return [
        { title: 'AQI', value: currentAQI?.aqi ?? '—', unit: '' },
        { title: 'PM2.5', value: currentAQI?.pm25 != null ? currentAQI.pm25.toFixed(1) : '—', unit: 'µg/m³' },
        { title: 'PM10', value: currentAQI?.pm10 != null ? currentAQI.pm10.toFixed(1) : '—', unit: 'µg/m³' }
      ];
    }

    const pollutantKey = pollutantKeys[activeTab];
    return [
      { title: activeTab, value: currentAQI?.[pollutantKey] != null ? (activeTab === 'CO' ? currentAQI[pollutantKey].toFixed(2) : currentAQI[pollutantKey].toFixed(1)) : '—', unit: activeTab === 'CO' ? 'mg/m³' : 'µg/m³' },
      { title: 'AQI', value: currentAQI?.aqi ?? '—', unit: '' },
      { title: 'Category', value: currentAQI?.category?.name ?? '—', unit: '' }
    ];
  };

  const summaryCards = getSummaryCards();
  const activeTabLabel = activeTab === 'AQI' ? 'AQI Overview' : activeTab === 'Weather' ? 'Weather Overview' : `${activeTab} Levels`;

  const handleCityChange = (city) => {
    setSelectedCity(city);
    setError(null);
  };

  const handleRetry = () => {
    if (selectedCity) {
      fetchAllData(selectedCity);
    }
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="grid grid-cols-1 xl:grid-cols-3 gap-6">
        <div className="xl:col-span-2 bg-slate-900/95 border border-slate-800 rounded-[2rem] p-8 text-white shadow-2xl overflow-hidden">
          <div className="flex flex-col sm:flex-row sm:items-start sm:justify-between gap-4 mb-6">
            <div>
              <p className="text-sm text-slate-400 uppercase tracking-[0.2em] mb-2">Dashboard • {selectedCity || 'India'}</p>
              <div className="flex flex-col sm:flex-row sm:items-center sm:gap-4">
                <h1 className="text-4xl font-bold tracking-tight">India Air Quality Index (AQI)</h1>
                <span className="inline-flex items-center rounded-full border border-cyan-500/30 bg-cyan-500/10 px-3 py-1 text-xs font-semibold uppercase tracking-[0.22em] text-cyan-300 shadow-sm shadow-cyan-500/10">
                  <span className="mr-2 h-2 w-2 rounded-full bg-emerald-400 shadow-[0_0_0_6px_rgba(16,185,129,0.08)]"></span>
                  {selectedCity ? 'Live city' : 'Explore'}
                </span>
              </div>
              <p className="text-sm text-slate-400 mt-3 max-w-2xl">
                Real-time PM2.5, PM10 air pollution level in India — track live AQI, weather, and pollutant health insights.
              </p>
            </div>
            <div className="flex flex-col sm:flex-row sm:items-center sm:justify-end gap-3">
              <CitySelector
                selectedCity={selectedCity}
                onCityChange={handleCityChange}
                cities={cities}
              />
              <button className="px-4 py-2 rounded-full bg-slate-800/80 border border-slate-700 text-slate-100 hover:bg-slate-700 transition">
                Locate me
              </button>
            </div>
          </div>

          <div className="grid grid-cols-2 sm:grid-cols-4 xl:grid-cols-8 gap-3 mb-6">
            {['AQI', 'Weather', 'PM2.5', 'PM10', 'CO', 'SO2', 'NO2', 'O3'].map((tab) => (
              <button
                key={tab}
                type="button"
                onClick={() => setActiveTab(tab)}
                className={`rounded-full px-4 py-2 text-sm font-semibold transition focus:outline-none ${activeTab === tab ? 'bg-slate-100 text-slate-950 shadow-sm shadow-cyan-500/20 ring-1 ring-cyan-500/30 underline decoration-cyan-400 decoration-2 underline-offset-4' : 'bg-slate-800/80 text-slate-300 hover:bg-slate-700'}`}
              >
                {tab}
              </button>
            ))}
          </div>

          <div className="mb-6">
            <div className="flex items-center justify-between mb-5">
              <div>
                <p className="text-xs uppercase tracking-[0.24em] text-slate-400">{activeTabLabel}</p>
                <p className="text-3xl font-bold text-white">{selectedCity || 'India'}</p>
              </div>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              {summaryCards.map((card) => (
                <div key={card.title} className="bg-slate-950/90 rounded-3xl p-6 border border-slate-800">
                  <p className="text-sm text-slate-400">{card.title}</p>
                  <p className="mt-4 text-4xl font-semibold text-white">
                    {card.value}
                    {card.unit && (
                      <span className="text-base font-medium text-slate-400 ml-2">{card.unit}</span>
                    )}
                  </p>
                </div>
              ))}
            </div>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            {(cities || []).slice(0, 4).map((city) => {
              const currentValue = city === selectedCity ? getMetricValue(activeTab, currentAQI) : '—';
              return (
                <div key={city} className="rounded-[1.5rem] bg-slate-950/90 border border-slate-800 p-5">
                  <p className="text-xs uppercase tracking-[0.24em] text-slate-500">{city}</p>
                  <p className="mt-4 text-3xl font-semibold text-white">{currentValue}</p>
                  <p className="text-sm text-slate-400 mt-2">{activeTab}</p>
                </div>
              );
            })}
          </div>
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
          <div className="grid grid-cols-1 xl:grid-cols-3 gap-6">
            <div className="xl:col-span-2 space-y-6">
              <div className="bg-slate-900/95 border border-slate-800 rounded-[2rem] p-8 text-white shadow-2xl overflow-hidden">
                <div className="grid grid-cols-1 lg:grid-cols-3 gap-4 mb-6">
                  <div className="lg:col-span-2">
                    <h2 className="text-sm text-slate-400 uppercase tracking-[0.24em] mb-3">Live AQI & weather</h2>
                    <p className="text-3xl font-bold tracking-tight">{selectedCity} Air Quality Overview</p>
                    <p className="mt-3 max-w-2xl text-slate-400">Real-time AQI, pollutant levels, weather conditions and station coverage for your selected city.</p>
                  </div>
                  <div className="rounded-[1.5rem] border border-slate-800 bg-slate-950/90 p-5 flex flex-col justify-between">
                    <div>
                      <p className="text-xs uppercase tracking-[0.24em] text-slate-500">AQI Status</p>
                      <p className="mt-4 text-5xl font-extrabold text-white">{currentAQI ? currentAQI.aqi : '—'}</p>
                      <p className="mt-2 text-slate-400">{currentAQI?.category?.name || 'No data'}</p>
                    </div>
                    <div className="mt-6 grid grid-cols-2 gap-3 text-slate-300 text-sm">
                      <div className="rounded-3xl bg-slate-950/80 p-3">
                        <p>PM2.5</p>
                        <p className="mt-2 text-xl font-semibold text-white">{currentAQI?.pm25 ? currentAQI.pm25.toFixed(1) : '—'}</p>
                      </div>
                      <div className="rounded-3xl bg-slate-950/80 p-3">
                        <p>PM10</p>
                        <p className="mt-2 text-xl font-semibold text-white">{currentAQI?.pm10 ? currentAQI.pm10.toFixed(1) : '—'}</p>
                      </div>
                    </div>
                  </div>
                </div>

                <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 text-slate-100">
                  <div className="rounded-3xl bg-slate-950/90 p-6 border border-slate-800">
                    <p className="text-sm text-slate-400">Temperature</p>
                    <p className="mt-4 text-3xl font-semibold">{weather?.temperature ?? '—'}°C</p>
                  </div>
                  <div className="rounded-3xl bg-slate-950/90 p-6 border border-slate-800">
                    <p className="text-sm text-slate-400">Humidity</p>
                    <p className="mt-4 text-3xl font-semibold">{weather?.humidity ?? '—'}%</p>
                  </div>
                  <div className="rounded-3xl bg-slate-950/90 p-6 border border-slate-800">
                    <p className="text-sm text-slate-400">Wind Speed</p>
                    <p className="mt-4 text-3xl font-semibold">{weather?.wind_speed ?? '—'} km/h</p>
                  </div>
                </div>
              </div>

              {chartData && (
                <div className="bg-slate-950/95 border border-slate-800 rounded-[2rem] p-6 shadow-2xl">
                  <div className="flex items-center justify-between mb-4">
                    <div>
                      <h3 className="text-lg font-semibold text-white">Historical AQI Trends</h3>
                      <p className="text-sm text-slate-400">Last 7 days</p>
                    </div>
                    <Link to={`/city/${selectedCity}`} className="inline-flex items-center rounded-full border border-slate-700 bg-slate-800/90 px-4 py-2 text-sm text-slate-100 hover:bg-slate-700 transition">View Details →</Link>
                  </div>
                  <Chart type="line" data={chartData} height={300} />
                </div>
              )}
            </div>

            <aside className="space-y-6">
              <div className="bg-slate-900/95 border border-slate-800 rounded-[2rem] p-6 shadow-2xl">
                <h4 className="text-sm uppercase tracking-[0.24em] text-slate-400 mb-4">Pollutants</h4>
                <div className="grid grid-cols-2 gap-3">
                  {currentAQI?.pm25 != null && (
                    <div className="rounded-3xl bg-slate-950/90 p-4 border border-slate-800">
                      <p className="text-xs text-slate-500">PM2.5</p>
                      <p className="mt-3 text-2xl font-semibold text-white">{currentAQI.pm25.toFixed(1)}</p>
                    </div>
                  )}
                  {currentAQI?.pm10 != null && (
                    <div className="rounded-3xl bg-slate-950/90 p-4 border border-slate-800">
                      <p className="text-xs text-slate-500">PM10</p>
                      <p className="mt-3 text-2xl font-semibold text-white">{currentAQI.pm10.toFixed(1)}</p>
                    </div>
                  )}
                  {currentAQI?.no2 != null && (
                    <div className="rounded-3xl bg-slate-950/90 p-4 border border-slate-800">
                      <p className="text-xs text-slate-500">NO2</p>
                      <p className="mt-3 text-2xl font-semibold text-white">{currentAQI.no2.toFixed(1)}</p>
                    </div>
                  )}
                  {currentAQI?.so2 != null && (
                    <div className="rounded-3xl bg-slate-950/90 p-4 border border-slate-800">
                      <p className="text-xs text-slate-500">SO2</p>
                      <p className="mt-3 text-2xl font-semibold text-white">{currentAQI.so2.toFixed(1)}</p>
                    </div>
                  )}
                  {currentAQI?.o3 != null && (
                    <div className="rounded-3xl bg-slate-950/90 p-4 border border-slate-800">
                      <p className="text-xs text-slate-500">O3</p>
                      <p className="mt-3 text-2xl font-semibold text-white">{currentAQI.o3.toFixed(1)}</p>
                    </div>
                  )}
                  {currentAQI?.co != null && (
                    <div className="rounded-3xl bg-slate-950/90 p-4 border border-slate-800">
                      <p className="text-xs text-slate-500">CO</p>
                      <p className="mt-3 text-2xl font-semibold text-white">{currentAQI.co.toFixed(2)}</p>
                    </div>
                  )}
                </div>
              </div>
            </aside>
          </div>
        </>
      ) : (
        <div className="card text-center py-12">
          <div className="max-w-md mx-auto">
            <div className="text-gray-400 dark:text-gray-500 mb-4">
              <svg className="w-16 h-16 mx-auto" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3.055 11H5a2 2 0 012 2v1a2 2 0 002 2 2 2 0 012 2v2.945M8 3.935V5.5A2.5 2.5 0 0010.5 8h.5a2 2 0 012 2 2 2 0 104 0 2 2 0 012-2h1.064M15 20.488V18a2 2 0 012-2h3.064M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-2">
              Select a City to Get Started
            </h3>
            <p className="text-gray-600 dark:text-gray-300">
              Choose a city from the dropdown to view air quality data, weather information, and predictions.
            </p>
          </div>
        </div>
      )}
    </div>
  );
};

export default Dashboard;
