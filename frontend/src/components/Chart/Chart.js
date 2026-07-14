import React from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  Title,
  Tooltip,
  Legend,
  Filler
} from 'chart.js';
import { Line, Bar } from 'react-chartjs-2';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  Title,
  Tooltip,
  Legend,
  Filler
);

const Chart = ({ type, data, options, height }) => {
  const defaultOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'top',
        labels: {
          color: (context) => context.chart.options.color || '#374151'
        }
      },
      tooltip: {
        mode: 'index',
        intersect: false,
      }
    },
    scales: {
      x: {
        grid: {
          color: (context) => context.chart.options.color === '#ffffff' ? '#374151' : '#e5e7eb'
        },
        ticks: {
          color: (context) => context.chart.options.color || '#374151'
        }
      },
      y: {
        grid: {
          color: (context) => context.chart.options.color === '#ffffff' ? '#374151' : '#e5e7eb'
        },
        ticks: {
          color: (context) => context.chart.options.color || '#374151'
        }
      }
    },
    color: '#374151',
    ...options
  };

  const chartHeight = height || 300;

  if (type === 'line') {
    return (
      <div style={{ height: chartHeight }}>
        <Line data={data} options={defaultOptions} />
      </div>
    );
  }

  if (type === 'bar') {
    return (
      <div style={{ height: chartHeight }}>
        <Bar data={data} options={defaultOptions} />
      </div>
    );
  }

  return null;
};

export default Chart;
