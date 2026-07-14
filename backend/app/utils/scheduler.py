"""Background scheduler to refresh live data periodically"""
from apscheduler.schedulers.background import BackgroundScheduler
import logging
from app.utils.database import get_all_cities, save_aqi_data, save_weather_data, get_city_by_name
from app.utils.helpers import fetch_current_aqi_from_api, fetch_weather_from_api, get_coords_for_city, compute_aqi_from_components
from flask import current_app

logger = logging.getLogger(__name__)


def refresh_city_data(app):
    """Fetch live data for all cities and save to DB. Expects Flask app instance."""
    with app.app_context():
        cities = get_all_cities()
        logger.info(f'Starting scheduled refresh for {len(cities)} cities')
        
        for city in cities:
            try:
                logger.info(f"Refreshing data for {city.name}")
                
                # Ensure we have coordinates
                lat, lon = city.latitude, city.longitude
                if not lat or not lon:
                    logger.info(f"Getting coordinates for {city.name}")
                    coords = get_coords_for_city(city.name)
                    if coords:
                        lat, lon = coords
                        logger.info(f"Coordinates found: {lat}, {lon}")
                    else:
                        logger.warning(f"Could not get coordinates for {city.name}, skipping")
                        continue

                # Fetch AQI using helpers (which will use WAQI first, then CPCB calculation)
                logger.info(f"Fetching AQI for {city.name}")
                aqi = fetch_current_aqi_from_api(city.name, latitude=lat, longitude=lon)
                if aqi:
                    logger.info(f"AQI data received for {city.name}: {aqi.get('aqi_value')}")
                    
                    # Prepare AQI data dictionary for save_aqi_data
                    aqi_data_dict = {
                        'aqi_value': int(aqi.get('aqi_value')) if aqi.get('aqi_value') else None,
                        'pm25': aqi.get('pollutants', {}).get('pm25'),
                        'pm10': aqi.get('pollutants', {}).get('pm10'),
                        'co': aqi.get('pollutants', {}).get('co'),
                        'no2': aqi.get('pollutants', {}).get('no2'),
                        'so2': aqi.get('pollutants', {}).get('so2'),
                        'o3': aqi.get('pollutants', {}).get('o3'),
                        'aqi_category': aqi.get('aqi_category', {}).get('name') if isinstance(aqi.get('aqi_category'), dict) else aqi.get('aqi_category'),
                        'dominant_pollutant': aqi.get('dominant_pollutant'),
                        'source': aqi.get('aqi_source', 'API'),
                        'aqi_source': aqi.get('aqi_source', 'API'),
                        'aqi_type': aqi.get('aqi_type', 'Live'),
                        'pollutant_source': 'OpenWeather Air Pollution API'
                    }
                    save_result = save_aqi_data(city.id, aqi_data_dict)
                    if save_result:
                        logger.info(f"AQI data saved for {city.name}")
                    else:
                        logger.warning(f"Failed to save AQI data for {city.name}")
                else:
                    logger.warning(f"No AQI data received for {city.name}")

                # Fetch weather
                logger.info(f"Fetching weather for {city.name}")
                weather = fetch_weather_from_api(city.name)
                if weather:
                    logger.info(f"Weather data received for {city.name}: {weather.get('temperature')}°C, Wind: {weather.get('wind_speed')} km/h")
                    save_result = save_weather_data(city.id, weather)
                    if save_result:
                        logger.info(f"Weather data saved for {city.name}")
                    else:
                        logger.warning(f"Failed to save weather data for {city.name}")
                else:
                    logger.warning(f"No weather data received for {city.name}")
                    
            except Exception as e:
                logger.error(f'Error refreshing data for {city.name}: {e}', exc_info=True)
        
        logger.info(f'Scheduled refresh completed for {len(cities)} cities')


def start_scheduler(app):
    """Start APScheduler to refresh live data every 5 minutes"""
    scheduler = BackgroundScheduler()
    # Schedule refresh_city_data with app bound
    scheduler.add_job(func=lambda: refresh_city_data(app), trigger='interval', minutes=5, id='refresh_city_data', replace_existing=True)
    scheduler.start()
    app.logger.info('Background scheduler started (refresh_city_data every 5 minutes)')
    return scheduler
