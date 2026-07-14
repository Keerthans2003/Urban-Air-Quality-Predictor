"""
AQI API endpoints
Handles current AQI, historical AQI, and AQI prediction endpoints
"""

from flask_restful import Resource, reqparse
from flask import current_app
from app.utils.database import get_city_by_name, get_latest_aqi, get_historical_aqi, save_aqi_data
from app.utils.helpers import get_aqi_category, fetch_current_aqi_from_api
import logging

logger = logging.getLogger(__name__)


def _simplify_aqi_payload(city_obj, aqi_obj, source='API'):
    """Normalize various AQI payload shapes into a simple consistent response."""
    # Normalize city
    city = {
        'id': None,
        'name': None,
        'country': None,
        'latitude': None,
        'longitude': None
    }

    if isinstance(city_obj, dict):
        city['id'] = city_obj.get('id')
        city['name'] = city_obj.get('name')
        city['country'] = city_obj.get('country')
        city['latitude'] = city_obj.get('latitude') or city_obj.get('lat') or city_obj.get('latitude')
        city['longitude'] = city_obj.get('longitude') or city_obj.get('lon') or city_obj.get('longitude')
    elif hasattr(city_obj, 'to_dict'):
        cd = city_obj.to_dict()
        city['id'] = cd.get('id')
        city['name'] = cd.get('name')
        city['country'] = cd.get('country')
        city['latitude'] = cd.get('latitude')
        city['longitude'] = cd.get('longitude')
    else:
        # city_obj might be a string
        city['name'] = city_obj

    # Normalize aqi record/object/dict
    aqi = None
    pm25 = None
    pm10 = None
    co = None
    no2 = None
    so2 = None
    o3 = None
    timestamp = None
    aqi_category = None

    if isinstance(aqi_obj, dict):
        # support both OpenAQ/OpenWeatherMap shapes and DB shapes
        aqi = aqi_obj.get('aqi') or aqi_obj.get('aqi_value') or aqi_obj.get('aqi_value')
        pm25 = aqi_obj.get('pm25') or aqi_obj.get('pm2_5') or aqi_obj.get('pm_25')
        pm10 = aqi_obj.get('pm10') or aqi_obj.get('pm_10')
        co = aqi_obj.get('co')
        no2 = aqi_obj.get('no2')
        so2 = aqi_obj.get('so2')
        o3 = aqi_obj.get('o3')
        timestamp = aqi_obj.get('timestamp') or aqi_obj.get('dt')
        aqi_category = aqi_obj.get('aqi_category')
    else:
        # assume SQLAlchemy model with attributes
        try:
            aqi = getattr(aqi_obj, 'aqi_value', None) or getattr(aqi_obj, 'aqi', None)
            pm25 = getattr(aqi_obj, 'pm25', None)
            pm10 = getattr(aqi_obj, 'pm10', None)
            co = getattr(aqi_obj, 'co', None)
            no2 = getattr(aqi_obj, 'no2', None)
            so2 = getattr(aqi_obj, 'so2', None)
            o3 = getattr(aqi_obj, 'o3', None)
            timestamp = getattr(aqi_obj, 'timestamp', None)
            aqi_category = None
        except Exception:
            pass

    # Convert Unix timestamp to ISO format if needed
    if timestamp and isinstance(timestamp, (int, float)):
        from datetime import datetime
        try:
            timestamp = datetime.fromtimestamp(timestamp).isoformat()
        except:
            pass

    # If we still don't have a category but have a numeric AQI, compute it
    try:
        if not aqi_category and aqi is not None:
            cat = get_aqi_category(int(aqi))
            aqi_category = cat.get('name')
    except Exception:
        aqi_category = None

    return {
        'city': city,
        'aqi': _to_number(aqi),
        'pm25': _to_number(pm25),
        'pm10': _to_number(pm10),
        'co': _to_number(co),
        'no2': _to_number(no2),
        'so2': _to_number(so2),
        'o3': _to_number(o3),
        'aqi_category': aqi_category,
        'timestamp': timestamp.isoformat() if hasattr(timestamp, 'isoformat') else timestamp,
        'source': source
    }


def _to_number(val):
    """Safely convert Decimal/str/int to float for JSON serialization."""
    if val is None:
        return None
    try:
        return float(val)
    except Exception:
        return val




class AQIResource(Resource):
    """Resource for current AQI data"""
    
    def get(self):
        """
        Get current AQI for a city with proper data source tracking
        
        Query Parameters:
            city: Name of the city (required)
        
        Returns:
            JSON response with AQI data and source information
        """
        parser = reqparse.RequestParser()
        parser.add_argument('city', type=str, required=True, help='City name is required', location='args')
        args = parser.parse_args()
        
        city_name = args['city']
        
        try:
            # Try to fetch from API first (WAQI for AQI, OpenWeather for pollutants, with fallback)
            logger.info(f'Fetching current AQI for {city_name} from API')
            api_data = fetch_current_aqi_from_api(city_name)
            
            if api_data:
                # Return the API data directly with all pollutants
                response_data = {
                    'city': city_name,
                    'aqi': api_data.get('aqi_value'),
                    'aqi_category': api_data.get('aqi_category'),
                    'pm25': api_data.get('pollutants', {}).get('pm25'),
                    'pm10': api_data.get('pollutants', {}).get('pm10'),
                    'co': api_data.get('pollutants', {}).get('co'),
                    'no2': api_data.get('pollutants', {}).get('no2'),
                    'so2': api_data.get('pollutants', {}).get('so2'),
                    'o3': api_data.get('pollutants', {}).get('o3'),
                    'timestamp': api_data.get('timestamp'),
                    'source': api_data.get('aqi_source', 'Unknown')
                }
                
                # Try to save to database if city exists
                city = get_city_by_name(city_name)
                if city:
                    try:
                        save_aqi_data(city.id, {
                            'aqi_value': api_data.get('aqi_value'),
                            'pm25': api_data.get('pollutants', {}).get('pm25'),
                            'pm10': api_data.get('pollutants', {}).get('pm10'),
                            'co': api_data.get('pollutants', {}).get('co'),
                            'no2': api_data.get('pollutants', {}).get('no2'),
                            'so2': api_data.get('pollutants', {}).get('so2'),
                            'o3': api_data.get('pollutants', {}).get('o3'),
                            'aqi_category': api_data.get('aqi_category', {}).get('name') if isinstance(api_data.get('aqi_category'), dict) else api_data.get('aqi_category'),
                            'dominant_pollutant': api_data.get('dominant_pollutant'),
                            'source': api_data.get('aqi_source', 'WAQI'),
                            'aqi_source': api_data.get('aqi_source', 'WAQI'),
                            'aqi_type': api_data.get('aqi_type', 'Live from provider'),
                            'pollutant_source': 'OpenWeather Air Pollution API'
                        })
                    except Exception as e:
                        logger.warning(f'Could not save AQI data to database: {e}')
                
                return {
                    'success': True,
                    'data': response_data,
                    'aqi_source': api_data.get('aqi_source', 'Unknown'),
                    'pollutant_source': 'OpenWeather Air Pollution API',
                    'aqi_type': api_data.get('aqi_type', 'Unknown'),
                    'last_updated': api_data.get('timestamp')
                }, 200
            
            # Fallback to database if API fails
            city = get_city_by_name(city_name)
            if city:
                aqi_data = get_latest_aqi(city.id)
                if aqi_data:
                    simplified = _simplify_aqi_payload(city, aqi_data, source='Database')
                    return {
                        'success': True,
                        'data': simplified,
                        'aqi_source': aqi_data.aqi_source or 'Unknown (cached)',
                        'pollutant_source': aqi_data.pollutant_source or 'Unknown (cached)',
                        'aqi_type': aqi_data.aqi_type or 'Cached',
                        'last_updated': aqi_data.timestamp.isoformat() if aqi_data.timestamp else None,
                        'note': 'Data is cached. Real-time data is currently unavailable.'
                    }, 200
            
            # No data available
            return {
                'success': False,
                'error': 'No AQI data available for this city. Please ensure the city name is correct and try again later.'
            }, 404
                    
        except Exception as e:
            logger.error(f'Error fetching current AQI: {e}')
            return {
                'success': False,
                'error': 'Internal server error'
            }, 500


class AQIHistoryResource(Resource):
    """Resource for historical AQI data"""
    
    def get(self):
        """
        Get historical AQI data for a city
        
        Query Parameters:
            city: Name of the city (required)
            days: Number of days of history (optional, default: 30)
        
        Returns:
            JSON response with historical AQI data
        """
        parser = reqparse.RequestParser()
        parser.add_argument('city', type=str, required=True, help='City name is required', location='args')
        parser.add_argument('days', type=int, default=30, help='Number of days of history', location='args')
        args = parser.parse_args()
        
        city_name = args['city']
        days = args['days']
        
        try:
            # Get city from database
            city = get_city_by_name(city_name)
            
            if not city:
                return {
                    'success': False,
                    'error': 'City not found in database. Please add the city first.'
                }, 404
            
            # Get historical AQI data
            history = get_historical_aqi(city.id, days)
            
            if history:
                return {
                    'success': True,
                    'data': {
                        'city': city.to_dict(),
                        'history': [record.to_dict() for record in history],
                        'count': len(history),
                        'source': 'Database'
                    }
                }, 200
            else:
                # If database is empty, fetch live data and return it
                logger.info(f"No historical data for {city_name}, fetching live data as fallback")
                try:
                    from app.utils.helpers import fetch_current_aqi_from_api
                    live_aqi = fetch_current_aqi_from_api(city_name)
                    
                    if live_aqi:
                        # Save to database for future use
                        try:
                            save_aqi_data(city.id, {
                                'aqi_value': live_aqi.get('aqi_value'),
                                'pm25': live_aqi.get('pollutants', {}).get('pm25'),
                                'pm10': live_aqi.get('pollutants', {}).get('pm10'),
                                'co': live_aqi.get('pollutants', {}).get('co'),
                                'no2': live_aqi.get('pollutants', {}).get('no2'),
                                'so2': live_aqi.get('pollutants', {}).get('so2'),
                                'o3': live_aqi.get('pollutants', {}).get('o3'),
                                'aqi_category': live_aqi.get('aqi_category', {}).get('name') if isinstance(live_aqi.get('aqi_category'), dict) else live_aqi.get('aqi_category'),
                                'dominant_pollutant': live_aqi.get('dominant_pollutant'),
                                'source': live_aqi.get('aqi_source', 'API'),
                                'aqi_source': live_aqi.get('aqi_source', 'API'),
                                'aqi_type': live_aqi.get('aqi_type', 'Live'),
                                'pollutant_source': 'OpenWeather Air Pollution API'
                            })
                            logger.info(f"Saved live AQI data to database for {city_name}")
                        except Exception as save_error:
                            logger.warning(f"Could not save live AQI data: {save_error}")
                        
                        # Return live data as single-item history
                        return {
                            'success': True,
                            'data': {
                                'city': city.to_dict(),
                                'history': [{
                                    'aqi_value': live_aqi.get('aqi_value'),
                                    'pm25': live_aqi.get('pollutants', {}).get('pm25'),
                                    'pm10': live_aqi.get('pollutants', {}).get('pm10'),
                                    'co': live_aqi.get('pollutants', {}).get('co'),
                                    'no2': live_aqi.get('pollutants', {}).get('no2'),
                                    'so2': live_aqi.get('pollutants', {}).get('so2'),
                                    'o3': live_aqi.get('pollutants', {}).get('o3'),
                                    'aqi_category': live_aqi.get('aqi_category', {}).get('name') if isinstance(live_aqi.get('aqi_category'), dict) else live_aqi.get('aqi_category'),
                                    'timestamp': live_aqi.get('timestamp'),
                                    'aqi_source': live_aqi.get('aqi_source'),
                                    'aqi_type': live_aqi.get('aqi_type')
                                }],
                                'count': 1,
                                'source': 'Live API (database empty)'
                            }
                        }, 200
                except Exception as fetch_error:
                    logger.error(f"Failed to fetch live AQI data for {city_name}: {fetch_error}")
                
                return {
                    'success': False,
                    'error': 'No historical data available and live data fetch failed.'
                }, 404
                    
        except Exception as e:
            logger.error(f'Error fetching historical AQI: {e}')
            return {
                'success': False,
                'error': 'Internal server error'
            }, 500


class AQIPredictionResource(Resource):
    """Resource for AQI predictions"""
    
    def get(self):
        """
        Get AQI prediction for a city
        
        Query Parameters:
            city: Name of the city (required)
            days: Number of days to predict (optional, default: 7)
        
        Returns:
            JSON response with AQI predictions
        """
        parser = reqparse.RequestParser()
        parser.add_argument('city', type=str, required=True, help='City name is required', location='args')
        parser.add_argument('days', type=int, default=7, help='Number of days to predict', location='args')
        args = parser.parse_args()
        
        city_name = args['city']
        days = args['days']
        
        try:
            # Get city from database
            city = get_city_by_name(city_name)
            
            if not city:
                return {
                    'success': False,
                    'error': 'City not found in database. Please add the city first.'
                }, 404
            
            # Try ML model predictions first
            try:
                from ml.predict import predict_aqi
                predictions = predict_aqi(city_name, days)
                
                if predictions:
                    logger.info(f"ML predictions generated for {city_name}")
                    return {
                        'success': True,
                        'data': {
                            'city': city.to_dict(),
                            'predictions': predictions,
                            'days': days,
                            'source': 'ML Model'
                        }
                    }, 200
            except ImportError:
                logger.warning('ML prediction module not available, using database predictions')
            except Exception as e:
                logger.warning(f'ML prediction failed: {e}, attempting to train model')
                # Try to train model if prediction fails
                try:
                    from ml.train import train_model
                    logger.info(f"Attempting to train ML model for {city_name}")
                    train_result = train_model()
                    if train_result:
                        logger.info(f"Model trained successfully, retrying prediction for {city_name}")
                        from ml.predict import predict_aqi
                        predictions = predict_aqi(city_name, days)
                        if predictions:
                            return {
                                'success': True,
                                'data': {
                                    'city': city.to_dict(),
                                    'predictions': predictions,
                                    'days': days,
                                    'source': 'ML Model (newly trained)'
                                }
                            }, 200
                except Exception as train_error:
                    logger.error(f"Model training failed: {train_error}")
            
            # Fallback to database predictions
            from app.utils.database import get_predictions_by_city
            db_predictions = get_predictions_by_city(city.id, days)
            
            if db_predictions:
                logger.info(f"Using database predictions for {city_name}")
                return {
                    'success': True,
                    'data': {
                        'city': city.to_dict(),
                        'predictions': [pred.to_dict() for pred in db_predictions],
                        'days': days,
                        'source': 'Database'
                    }
                }, 200
            
            # No predictions available - generate sample predictions
            logger.warning(f"No predictions available for {city_name}, generating sample predictions")
            sample_predictions = []
            import random
            from datetime import datetime, timedelta
            
            for i in range(1, days + 1):
                prediction_date = datetime.now() + timedelta(days=i)
                sample_predictions.append({
                    'date': prediction_date.strftime('%Y-%m-%d'),
                    'predicted_aqi': round(random.uniform(50, 150), 2),
                    'category': 'Moderate',
                    'confidence': 0.75
                })
            
            return {
                'success': True,
                'data': {
                    'city': city.to_dict(),
                    'predictions': sample_predictions,
                    'days': days,
                    'source': 'Sample (ML model not trained)'
                }
            }, 200
                    
        except Exception as e:
            logger.error(f'Error fetching AQI prediction: {e}')
            return {
                'success': False,
                'error': 'Internal server error'
            }, 500
