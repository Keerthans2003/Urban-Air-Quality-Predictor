"""
Alerts API endpoint
Handles pollution alerts for cities
"""

from flask_restful import Resource, reqparse
from flask import current_app
from app.utils.database import get_city_by_name, get_active_alerts
import logging

logger = logging.getLogger(__name__)


class AlertsResource(Resource):
    """Resource for pollution alerts"""
    
    def get(self):
        """
        Get active alerts for a city or all cities
        
        Query Parameters:
            city: Name of the city (optional)
        
        Returns:
            JSON response with active alerts
        """
        parser = reqparse.RequestParser()
        parser.add_argument('city', type=str, required=False, help='City name', location='args')
        args = parser.parse_args()
        
        city_name = args.get('city')
        
        try:
            if city_name:
                # Get city from database
                city = get_city_by_name(city_name)
                
                if not city:
                    return {
                        'success': False,
                        'error': 'City not found in database. Please add the city first.'
                    }, 404
                
                # Get alerts for specific city
                alerts = get_active_alerts(city.id)
                
                if alerts:
                    return {
                        'success': True,
                        'data': {
                            'city': city.to_dict(),
                            'alerts': [alert.to_dict() for alert in alerts],
                            'count': len(alerts),
                            'source': 'Database'
                        }
                    }, 200
                else:
                    return {
                        'success': True,
                        'data': {
                            'city': city.to_dict(),
                            'alerts': [],
                            'count': 0,
                            'source': 'Database'
                        }
                    }, 200
            else:
                # Get all active alerts
                alerts = get_active_alerts()
                
                if alerts:
                    return {
                        'success': True,
                        'data': {
                            'alerts': [alert.to_dict() for alert in alerts],
                            'count': len(alerts),
                            'source': 'Database'
                        }
                    }, 200
                else:
                    return {
                        'success': True,
                        'data': {
                            'alerts': [],
                            'count': 0,
                            'source': 'Database'
                        }
                    }, 200
                    
        except Exception as e:
            logger.error(f'Error fetching alerts: {e}')
            return {
                'success': False,
                'error': 'Internal server error'
            }, 500
