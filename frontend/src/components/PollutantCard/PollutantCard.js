import React from 'react';

const PollutantCard = ({ pollutant, value, unit, color, small = false }) => {
  return (
    <div className={`card ${small ? 'p-3' : ''}`}>
      <div className={`flex items-center justify-between ${small ? 'gap-3' : ''}`}>
        <div>
          <p className={`${small ? 'text-xs' : 'text-sm'} font-medium text-gray-600 dark:text-gray-300`}>{pollutant}</p>
          <p className={`${small ? 'text-lg' : 'text-2xl'} font-bold text-gray-900 dark:text-white mt-1`}>{value}
            <span className={`text-sm font-normal text-gray-500 dark:text-gray-400 ml-1 ${small ? 'text-xs' : ''}`}>{unit}</span>
          </p>
        </div>
        <div
          className={`${small ? 'w-9 h-9' : 'w-12 h-12'} rounded-full flex items-center justify-center shadow-sm`} 
          style={{ backgroundColor: color }}
        >
          <span className={`${small ? 'text-sm' : 'text-lg'} text-white font-bold`}>{pollutant.charAt(0)}</span>
        </div>
      </div>
    </div>
  );
};

export default PollutantCard;
