import React from 'react';
import { MapPin } from 'lucide-react';

const CitySelector = ({ selectedCity, onCityChange, cities }) => {
  return (
    <div className="relative">
      <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
        <MapPin className="h-5 w-5 text-gray-400" />
      </div>
      <select
        value={selectedCity}
        onChange={(e) => onCityChange(e.target.value)}
        className="input-field pl-10 appearance-none cursor-pointer"
        style={{ color: 'black', backgroundColor: 'white' }}
      >
        <option value="">Select a city</option>
        {cities.map((city) => (
          <option key={city} value={city} style={{ color: 'black', backgroundColor: 'white' }}>
            {city}
          </option>
        ))}
      </select>
      <div className="absolute inset-y-0 right-0 flex items-center px-2 pointer-events-none">
        <svg className="h-4 w-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 9l-7 7-7-7" />
        </svg>
      </div>
    </div>
  );
};

export default CitySelector;
