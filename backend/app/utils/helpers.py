"""
Helper functions for API endpoints
Handles API calls to external services and utility functions
"""

import requests
import logging
from flask import current_app

logger = logging.getLogger(__name__)


def get_aqi_category(aqi_value):
    """
    Get AQI category based on AQI value (CPCB Standards)
    
    Args:
        aqi_value: AQI value (0-500)
    
    Returns:
        Dictionary with category information
    """
    from app.config import Config
    from app.utils.aqi_calculator import AQICalculator
    
    # Use the AQICalculator for CPCB standards
    return AQICalculator.get_aqi_category(aqi_value)


def fetch_current_aqi_from_api(city_name, latitude=None, longitude=None):
    """
    Fetch current AQI data from WAQI or calculate from pollutants using CPCB standards
    
    Args:
        city_name: Name of the city
        latitude: Optional latitude
        longitude: Optional longitude
    
    Returns:
        Dictionary with AQI data or None
    """
    try:
        from app.utils.api_fetcher import APIDataFetcher
        from app.utils.aqi_calculator import AQICalculator
        
        fetcher = APIDataFetcher()
        logger.info(f"Fetching AQI for {city_name} - Attempting WAQI API first")
        
        # Try to fetch AQI from WAQI (actual AQI value from provider)
        aqi_data = fetcher.fetch_aqi(city_name, latitude, longitude)
        
        if aqi_data:
            logger.info(f"Live AQI data retrieved for {city_name}: AQI={aqi_data.get('aqi_value')}, Source={aqi_data.get('source')}")
            
            # Store mugilu.live weather data for later use
            if 'wind_speed' in aqi_data:
                logger.info(f"Using mugilu.live wind data: {aqi_data.get('wind_speed')} km/h")
            
            return {
                'city': city_name,
                'aqi_value': aqi_data.get('aqi_value'),
                'aqi_category': AQICalculator.get_aqi_category(aqi_data.get('aqi_value')),
                'pollutants': aqi_data.get('pollutants', {}),
                'timestamp': aqi_data.get('timestamp'),
                'aqi_source': aqi_data.get('source', 'Live Monitoring API'),
                'aqi_type': 'Live from provider',
                'station': aqi_data.get('station', 'Unknown'),
                'wind_speed': aqi_data.get('wind_speed'),
                'wind_gust': aqi_data.get('wind_gust'),
                'wind_direction': aqi_data.get('wind_direction'),
                'temperature': aqi_data.get('temperature'),
                'humidity': aqi_data.get('humidity')
            }
        
        # Fallback: Calculate AQI from OpenWeather pollutants using CPCB standards
        logger.warning(f'WAQI not available for {city_name}, calculating AQI from pollutants using CPCB standards')
        
        # Get coordinates if not provided
        if not latitude or not longitude:
            logger.info(f"Getting coordinates for {city_name}")
            coords = fetcher.get_coordinates(city_name)
            if coords:
                latitude, longitude = coords
                logger.info(f"Coordinates found for {city_name}: {latitude}, {longitude}")
            else:
                logger.error(f'Could not get coordinates for {city_name}')
                return None
        
        # Fetch pollutants from OpenWeather
        logger.info(f"Fetching pollutant data from OpenWeather for {city_name}")
        pollutant_data = fetcher.fetch_pollutants(latitude, longitude)
        
        if pollutant_data and pollutant_data.get('pollutants'):
            pollutants = pollutant_data.get('pollutants', {})
            logger.info(f"Pollutants retrieved: {pollutants}")
            
            # Calculate AQI using CPCB standards
            aqi_result = AQICalculator.calculate_aqi(pollutants)
            
            if aqi_result:
                logger.info(f"Calculated AQI using CPCB standards for {city_name}: AQI={aqi_result.get('aqi_value')}, Dominant Pollutant={aqi_result.get('dominant_pollutant')}")
                return {
                    'city': city_name,
                    'aqi_value': aqi_result.get('aqi_value'),
                    'aqi_category': aqi_result.get('category'),
                    'pollutants': pollutants,
                    'timestamp': pollutant_data.get('timestamp'),
                    'aqi_source': 'Calculated from OpenWeather Air Pollution API',
                    'aqi_type': 'Calculated',
                    'dominant_pollutant': aqi_result.get('dominant_pollutant')
                }
            else:
                logger.error(f"Failed to calculate AQI from pollutants for {city_name}")
        else:
            logger.error(f"Failed to fetch pollutant data for {city_name}")
        
        return None
        
    except Exception as e:
        logger.error(f'Error fetching AQI from API for {city_name}: {e}')
        return None


def fetch_weather_from_api(city_name):
    """
    Fetch weather data from OpenWeather Current Weather API
    
    Args:
        city_name: Name of the city
    
    Returns:
        Dictionary with weather data or None
    """
    try:
        from app.utils.api_fetcher import APIDataFetcher
        
        fetcher = APIDataFetcher()
        weather_data = fetcher.fetch_weather(city_name)
        
        if weather_data:
            # Add cardinal direction
            wind_deg = weather_data.get('wind_direction', 0)
            cardinal_directions = ['N', 'NNE', 'NE', 'ENE', 'E', 'ESE', 'SE', 'SSE', 'S', 'SSW', 'SW', 'WSW', 'W', 'WNW', 'NW', 'NNW']
            wind_direction_cardinal = cardinal_directions[int((wind_deg + 11.25) / 22.5) % 16] if wind_deg else 'N'
            
            return {
                'city': city_name,
                'temperature': weather_data.get('temperature'),
                'feels_like': weather_data.get('feels_like'),
                'humidity': weather_data.get('humidity'),
                'wind_speed': weather_data.get('wind_speed'),  # Already in km/h
                'wind_direction': wind_deg,
                'wind_direction_cardinal': wind_direction_cardinal,
                'pressure': weather_data.get('pressure'),
                'visibility': weather_data.get('visibility'),  # Already in km
                'cloud_coverage': weather_data.get('cloud_coverage'),
                'weather_condition': weather_data.get('weather_description'),
                'weather_icon': weather_data.get('weather_icon'),
                'sunrise': weather_data.get('sunrise'),
                'sunset': weather_data.get('sunset'),
                'timestamp': weather_data.get('timestamp'),
                'source': weather_data.get('source', 'OpenWeather Current API'),
                'source_url': 'https://openweathermap.org/api/one-call-api'
            }
        
        return None
        
    except Exception as e:
        logger.error(f'Error fetching weather from API: {e}')
        return None


def validate_city_name(city_name):
    """
    Validate city name
    
    Args:
        city_name: City name to validate
    
    Returns:
        Boolean indicating validity
    """
    if not city_name or not isinstance(city_name, str):
        return False
    
    if len(city_name.strip()) < 2 or len(city_name.strip()) > 100:
        return False
    
    return True


def get_coords_for_city(city_name):
    """Return (lat, lon) for a city using DB or OpenWeather geocoding"""
    try:
        from app.utils.database import get_city_by_name
        openweather_api_key = current_app.config.get('OPENWEATHER_API_KEY')

        city = get_city_by_name(city_name)
        if city and city.latitude and city.longitude:
            return float(city.latitude), float(city.longitude)

        if openweather_api_key:
            geo_url = "https://api.openweathermap.org/geo/1.0/direct"
            geo_params = {'q': city_name, 'limit': 1, 'appid': openweather_api_key}
            resp = requests.get(geo_url, params=geo_params, timeout=10)
            if resp.status_code == 200 and resp.json():
                loc = resp.json()[0]
                return loc.get('lat'), loc.get('lon')

    except Exception:
        return None


def _aqi_subindex(conc, breakpoints):
    """Helper to compute sub-index for a pollutant using breakpoints"""
    for (c_low, c_high, i_low, i_high) in breakpoints:
        if c_low <= conc <= c_high:
            # linear interpolation
            return ((i_high - i_low) / (c_high - c_low)) * (conc - c_low) + i_low
    return None


def compute_aqi_from_components(components: dict):
    """Compute AQI from pollutant components using CPCB (Indian) official standards.

    Returns the max sub-index rounded to nearest int.
    """
    try:
        from app.utils.aqi_calculator import AQICalculator
        
        # Map component names to pollutant names expected by AQICalculator
        pollutant_mapping = {
            'pm2_5': 'pm25',
            'pm10': 'pm10',
            'no2': 'no2',
            'so2': 'so2',
            'co': 'co',
            'o3': 'o3'
        }
        
        # Build pollutants dict with correct names
        pollutants = {}
        for comp_name, pollutant_name in pollutant_mapping.items():
            if components.get(comp_name) is not None:
                pollutants[pollutant_name] = float(components.get(comp_name))
        
        if not pollutants:
            logger.warning("No valid pollutant components found for AQI calculation")
            return None
        
        # Use CPCB AQI calculator
        aqi_result = AQICalculator.calculate_aqi(pollutants)
        
        if aqi_result:
            logger.info(f"Calculated AQI using CPCB standards: {aqi_result.get('aqi_value')}")
            return int(aqi_result.get('aqi_value'))
        
        return None
    except Exception as e:
        logger.error(f"Error computing AQI from components: {e}")
        return None


def sanitize_input(input_string):
    """
    Sanitize user input to prevent injection attacks
    
    Args:
        input_string: Input string to sanitize
    
    Returns:
        Sanitized string
    """
    if not input_string:
        return ''
    
    # Remove potentially dangerous characters
    dangerous_chars = ['<', '>', '"', "'", ';', '&', '|', '$', '`']
    sanitized = input_string
    
    for char in dangerous_chars:
        sanitized = sanitized.replace(char, '')
    
    return sanitized.strip()
