"""
Database utility functions
Handles database connection and common database operations
"""

from app.models import db, City, Weather, AQIHistory, Prediction, Alert, ModelMetadata
from flask import current_app
import logging

logger = logging.getLogger(__name__)


def init_db(app):
    """
    Initialize database with the Flask app
    Creates all tables if they don't exist
    
    Args:
        app: Flask application instance
    """
    try:
        db.init_app(app)
        with app.app_context():
            db.create_all()
            logger.info('Database tables created successfully')
    except Exception as e:
        logger.error(f'Error initializing database: {e}')
        raise


def get_city_by_name(city_name):
    """
    Get a city by name
    
    Args:
        city_name: Name of the city
    
    Returns:
        City object or None
    """
    try:
        city = City.query.filter(City.name.ilike(f'%{city_name}%')).first()
        return city
    except Exception as e:
        logger.error(f'Error getting city by name: {e}')
        return None


def get_city_by_id(city_id):
    """
    Get a city by ID
    
    Args:
        city_id: ID of the city
    
    Returns:
        City object or None
    """
    try:
        city = City.query.get(city_id)
        return city
    except Exception as e:
        logger.error(f'Error getting city by ID: {e}')
        return None


def get_all_cities():
    """
    Get all cities
    
    Returns:
        List of City objects
    """
    try:
        cities = City.query.all()
        return cities
    except Exception as e:
        logger.error(f'Error getting all cities: {e}')
        return []


def create_city(name, country, latitude=None, longitude=None, population=None):
    """
    Create a new city
    
    Args:
        name: City name
        country: Country name
        latitude: Latitude (optional)
        longitude: Longitude (optional)
        population: Population (optional)
    
    Returns:
        Created City object or None
    """
    try:
        city = City(
            name=name,
            country=country,
            latitude=latitude,
            longitude=longitude,
            population=population
        )
        db.session.add(city)
        db.session.commit()
        logger.info(f'City created: {name}')
        return city
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error creating city: {e}')
        return None


def get_latest_weather(city_id):
    """
    Get the latest weather data for a city
    
    Args:
        city_id: ID of the city
    
    Returns:
        Weather object or None
    """
    try:
        weather = Weather.query.filter_by(city_id=city_id).order_by(Weather.timestamp.desc()).first()
        return weather
    except Exception as e:
        logger.error(f'Error getting latest weather: {e}')
        return None


def get_latest_aqi(city_id):
    """
    Get the latest AQI data for a city
    
    Args:
        city_id: ID of the city
    
    Returns:
        AQIHistory object or None
    """
    try:
        aqi = AQIHistory.query.filter_by(city_id=city_id).order_by(AQIHistory.timestamp.desc()).first()
        return aqi
    except Exception as e:
        logger.error(f'Error getting latest AQI: {e}')
        return None


def get_historical_aqi(city_id, days=30):
    """
    Get historical AQI data for a city
    
    Args:
        city_id: ID of the city
        days: Number of days of history to retrieve
    
    Returns:
        List of AQIHistory objects
    """
    try:
        from datetime import datetime, timedelta
        start_date = datetime.utcnow() - timedelta(days=days)
        aqi_history = AQIHistory.query.filter(
            AQIHistory.city_id == city_id,
            AQIHistory.timestamp >= start_date
        ).order_by(AQIHistory.timestamp.asc()).all()
        return aqi_history
    except Exception as e:
        logger.error(f'Error getting historical AQI: {e}')
        return []


def save_aqi_data(city_id, aqi_data):
    """
    Save AQI data to the database with source tracking
    
    Args:
        city_id: ID of the city
        aqi_data: Dictionary containing AQI data
    
    Returns:
        Created AQIHistory object or None
    """
    try:
        logger.info(f"Saving AQI data for city_id: {city_id}, AQI: {aqi_data.get('aqi_value')}, Source: {aqi_data.get('aqi_source')}")
        
        # Check if dominant_pollutant column exists in database
        try:
            # Try to create with dominant_pollutant
            aqi = AQIHistory(
                city_id=city_id,
                aqi_value=aqi_data.get('aqi_value'),
                pm25=aqi_data.get('pm25'),
                pm10=aqi_data.get('pm10'),
                co=aqi_data.get('co'),
                no2=aqi_data.get('no2'),
                so2=aqi_data.get('so2'),
                o3=aqi_data.get('o3'),
                aqi_category=aqi_data.get('aqi_category'),
                dominant_pollutant=aqi_data.get('dominant_pollutant'),
                data_source=aqi_data.get('source'),
                aqi_source=aqi_data.get('aqi_source'),  # Track AQI source
                aqi_type=aqi_data.get('aqi_type'),  # Track if live or calculated
                pollutant_source=aqi_data.get('pollutant_source', 'OpenWeather Air Pollution API')  # Track pollutant source
            )
        except Exception as schema_error:
            # If dominant_pollutant column doesn't exist, try without it
            logger.warning(f"Schema issue detected, trying without dominant_pollutant: {schema_error}")
            aqi = AQIHistory(
                city_id=city_id,
                aqi_value=aqi_data.get('aqi_value'),
                pm25=aqi_data.get('pm25'),
                pm10=aqi_data.get('pm10'),
                co=aqi_data.get('co'),
                no2=aqi_data.get('no2'),
                so2=aqi_data.get('so2'),
                o3=aqi_data.get('o3'),
                aqi_category=aqi_data.get('aqi_category'),
                data_source=aqi_data.get('source'),
                aqi_source=aqi_data.get('aqi_source'),  # Track AQI source
                aqi_type=aqi_data.get('aqi_type'),  # Track if live or calculated
                pollutant_source=aqi_data.get('pollutant_source', 'OpenWeather Air Pollution API')  # Track pollutant source
            )
        
        db.session.add(aqi)
        db.session.commit()
        logger.info(f'AQI data saved successfully for city_id: {city_id}, AQI: {aqi.aqi_value}, Source: {aqi.aqi_source}')
        return aqi
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error saving AQI data for city_id {city_id}: {e}', exc_info=True)
        return None


def save_weather_data(city_id, weather_data):
    """
    Save weather data to the database with source tracking
    
    Args:
        city_id: ID of the city
        weather_data: Dictionary containing weather data
    
    Returns:
        Created Weather object or None
    """
    try:
        logger.info(f"Saving weather data for city_id: {city_id}, Temp: {weather_data.get('temperature')}°C, Wind: {weather_data.get('wind_speed')} km/h, Source: {weather_data.get('source')}")
        
        weather = Weather(
            city_id=city_id,
            temperature=weather_data.get('temperature'),
            feels_like=weather_data.get('feels_like'),
            humidity=weather_data.get('humidity'),
            wind_speed=weather_data.get('wind_speed'),  # km/h
            wind_direction=weather_data.get('wind_direction'),
            wind_direction_cardinal=weather_data.get('wind_direction_cardinal'),
            pressure=weather_data.get('pressure'),
            visibility=weather_data.get('visibility'),  # km
            cloud_coverage=weather_data.get('cloud_coverage'),
            weather_condition=weather_data.get('weather_condition'),
            weather_icon=weather_data.get('weather_icon'),
            sunrise=weather_data.get('sunrise'),
            sunset=weather_data.get('sunset'),
            weather_source=weather_data.get('source', 'OpenWeather Current API')
        )
        db.session.add(weather)
        db.session.commit()
        logger.info(f'Weather data saved successfully for city_id: {city_id}, Temp: {weather.temperature}°C, Wind: {weather.wind_speed} km/h')
        return weather
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error saving weather data for city_id {city_id}: {e}', exc_info=True)
        return None


def save_prediction(city_id, predicted_aqi, prediction_date, model_used, model_version=None, confidence_score=None):
    """
    Save prediction data to the database
    
    Args:
        city_id: ID of the city
        predicted_aqi: Predicted AQI value
        prediction_date: Date of prediction
        model_used: Name of the model used
        model_version: Version of the model (optional)
        confidence_score: Confidence score of the prediction (optional)
    
    Returns:
        Created Prediction object or None
    """
    try:
        prediction = Prediction(
            city_id=city_id,
            predicted_aqi=predicted_aqi,
            prediction_date=prediction_date,
            model_used=model_used,
            model_version=model_version,
            confidence_score=confidence_score
        )
        db.session.add(prediction)
        db.session.commit()
        logger.info(f'Prediction saved for city_id: {city_id}')
        return prediction
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error saving prediction: {e}')
        return None


def get_predictions_by_city(city_id, days=7):
    """
    Get predictions for a city for the next N days
    
    Args:
        city_id: ID of the city
        days: Number of days of predictions to retrieve
    
    Returns:
        List of Prediction objects
    """
    try:
        from datetime import datetime, timedelta
        start_date = datetime.utcnow().date()
        end_date = start_date + timedelta(days=days)
        
        predictions = Prediction.query.filter(
            Prediction.city_id == city_id,
            Prediction.prediction_date >= start_date,
            Prediction.prediction_date <= end_date
        ).order_by(Prediction.prediction_date.asc()).all()
        
        return predictions
    except Exception as e:
        logger.error(f'Error getting predictions by city: {e}')
        return []


def get_active_alerts(city_id=None):
    """
    Get active alerts for a city or all cities
    
    Args:
        city_id: ID of the city (optional)
    
    Returns:
        List of Alert objects
    """
    try:
        if city_id:
            alerts = Alert.query.filter_by(city_id=city_id, is_active=True).all()
        else:
            alerts = Alert.query.filter_by(is_active=True).all()
        return alerts
    except Exception as e:
        logger.error(f'Error getting active alerts: {e}')
        return []


def get_active_model():
    """
    Get the currently active ML model
    
    Returns:
        ModelMetadata object or None
    """
    try:
        model = ModelMetadata.query.filter_by(is_active=True).first()
        return model
    except Exception as e:
        logger.error(f'Error getting active model: {e}')
        return None


def add_or_update_city(name, country='India', latitude=None, longitude=None, population=None):
    """Create or update a city entry. If coordinates are missing, attempts to geocode using helpers."""
    try:
        city = City.query.filter(City.name.ilike(f'%{name}%')).first()
        if not city:
            # Try to get coordinates via helpers
            from app.utils.helpers import get_coords_for_city
            coords = None
            if not latitude or not longitude:
                coords = get_coords_for_city(name)
            lat = latitude if latitude else (coords[0] if coords else None)
            lon = longitude if longitude else (coords[1] if coords else None)

            city = City(name=name, country=country, latitude=lat, longitude=lon, population=population)
            db.session.add(city)
        else:
            updated = False
            if latitude and not city.latitude:
                city.latitude = latitude
                updated = True
            if longitude and not city.longitude:
                city.longitude = longitude
                updated = True
            if population and not city.population:
                city.population = population
                updated = True
            if updated:
                db.session.add(city)

        db.session.commit()
        logger.info(f'City added/updated: {name}')
        return city
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error adding/updating city {name}: {e}')
        return None
