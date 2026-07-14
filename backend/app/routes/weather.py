"""
Weather API endpoint
Handles weather data for cities
"""

from flask_restful import Resource, reqparse
from flask import current_app
from app.utils.database import get_city_by_name, get_latest_weather, save_weather_data
from app.utils.helpers import fetch_weather_from_api, fetch_current_aqi_from_api
from app.utils.api_fetcher import APIDataFetcher
import logging

logger = logging.getLogger(__name__)


class WeatherResource(Resource):
    """Resource for weather data"""
    
    def get(self):
        """
        Get current weather for a city
        
        Query Parameters:
            city: Name of the city (required)
        
        Returns:
            JSON response with weather data and source information
        """
        parser = reqparse.RequestParser()
        parser.add_argument('city', type=str, required=True, help='City name is required', location='args')
        args = parser.parse_args()
        
        city_name = args['city']
        
        try:
            # Try to fetch weather from mugilu.live first (more accurate wind data)
            logger.info(f'Fetching weather for {city_name} - trying mugilu.live first')
            fetcher = APIDataFetcher()
            
            # Get city coordinates
            city = get_city_by_name(city_name)
            lat = city.latitude if city else None
            lon = city.longitude if city else None
            
            # Try mugilu.live for accurate wind data
            aqi_data = fetcher.fetch_aqi(city_name, lat, lon)
            
            if aqi_data and 'wind_speed' in aqi_data and aqi_data['wind_speed'] is not None:
                logger.info(f'Using mugilu.live weather data for {city_name}')
                
                # Build weather data from mugilu.live
                weather_data = {
                    'temperature': aqi_data.get('temperature'),
                    'humidity': aqi_data.get('humidity'),
                    'wind_speed': aqi_data.get('wind_speed'),
                    'wind_gust': aqi_data.get('wind_gust'),
                    'wind_direction': aqi_data.get('wind_direction'),
                    'source': 'mugilu.live (Open-Meteo)',
                    'units': {
                        'temperature': '°C',
                        'wind_speed': 'km/h',
                        'humidity': '%'
                    }
                }
                
                # Fill missing fields with OpenWeather data
                openweather_data = fetch_weather_from_api(city_name)
                if openweather_data:
                    if not weather_data.get('temperature'):
                        weather_data['temperature'] = openweather_data.get('temperature')
                    if not weather_data.get('humidity'):
                        weather_data['humidity'] = openweather_data.get('humidity')
                    weather_data['feels_like'] = openweather_data.get('feels_like')
                    weather_data['pressure'] = openweather_data.get('pressure')
                    weather_data['visibility'] = openweather_data.get('visibility')
                    weather_data['cloud_coverage'] = openweather_data.get('cloud_coverage')
                    weather_data['weather'] = openweather_data.get('weather')
                    weather_data['sunrise'] = openweather_data.get('sunrise')
                    weather_data['sunset'] = openweather_data.get('sunset')
                
                # Try to save to database
                if city:
                    try:
                        save_weather_data(city.id, weather_data)
                    except Exception as e:
                        logger.warning(f'Could not save weather data to database: {e}')
                
                return {
                    'success': True,
                    'data': weather_data,
                    'source': 'mugilu.live (Open-Meteo) - Enhanced with OpenWeather'
                }
            
            # Fallback to OpenWeather API
            logger.info(f'mugilu.live weather not available, using OpenWeather API')
            api_data = fetch_weather_from_api(city_name)
            
            if api_data:
                # Try to save to database if city exists
                if city:
                    try:
                        save_weather_data(city.id, api_data)
                    except Exception as e:
                        logger.warning(f'Could not save weather data to database: {e}')
                
                return {
                    'success': True,
                    'data': api_data,
                    'source': api_data.get('source', 'OpenWeather Current API'),
                    'units': {
                        'temperature': '°C',
                        'wind_speed': 'km/h',
                        'visibility': 'km',
                        'pressure': 'hPa'
                    }
                }, 200
            
            # Fallback to database if API fails
            city = get_city_by_name(city_name)
            if city:
                weather_data = get_latest_weather(city.id)
                if weather_data:
                    return {
                        'success': True,
                        'data': weather_data.to_dict(),
                        'source': weather_data.weather_source or 'Database (cached)',
                        'units': {
                            'temperature': '°C',
                            'wind_speed': 'km/h',
                            'visibility': 'km',
                            'pressure': 'hPa'
                        }
                    }, 200
            
            # No data available
            return {
                'success': False,
                'error': 'No weather data available for this city. Please ensure the city name is correct and try again later.'
            }, 404
                    
        except Exception as e:
            logger.error(f'Error fetching weather: {e}')
            return {
                'success': False,
                'error': 'Internal server error'
            }, 500
