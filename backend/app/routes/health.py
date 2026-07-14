"""
Health advice API endpoint
Provides health recommendations based on AQI levels
"""

from flask_restful import Resource, reqparse
from flask import current_app
import logging

logger = logging.getLogger(__name__)


class HealthAdviceResource(Resource):
    """Resource for health advice based on AQI"""
    
    def get(self):
        """
        Get health advice based on AQI value
        
        Query Parameters:
            aqi: AQI value (optional, if not provided, returns general advice)
            category: AQI category (optional)
        
        Returns:
            JSON response with health advice
        """
        parser = reqparse.RequestParser()
        parser.add_argument('aqi', type=int, required=False, help='AQI value', location='args')
        parser.add_argument('category', type=str, required=False, help='AQI category', location='args')
        args = parser.parse_args()
        
        aqi_value = args.get('aqi')
        category = args.get('category')
        
        try:
            # Determine advice based on AQI value or category
            if aqi_value is not None:
                advice = self._get_advice_by_aqi(aqi_value)
            elif category:
                advice = self._get_advice_by_category(category)
            else:
                # Return general advice for all categories
                advice = self._get_all_advice()
            
            return {
                'success': True,
                'data': advice
            }, 200
                    
        except Exception as e:
            logger.error(f'Error fetching health advice: {e}')
            return {
                'success': False,
                'error': 'Internal server error'
            }, 500
    
    def _get_advice_by_aqi(self, aqi_value):
        """Get health advice based on AQI value"""
        if aqi_value <= 50:
            return self._get_advice_by_category('Good')
        elif aqi_value <= 100:
            return self._get_advice_by_category('Moderate')
        elif aqi_value <= 150:
            return self._get_advice_by_category('Unhealthy for Sensitive Groups')
        elif aqi_value <= 200:
            return self._get_advice_by_category('Unhealthy')
        elif aqi_value <= 300:
            return self._get_advice_by_category('Very Unhealthy')
        else:
            return self._get_advice_by_category('Hazardous')
    
    def _get_advice_by_category(self, category):
        """Get health advice based on AQI category"""
        advice_map = {
            'Good': {
                'category': 'Good',
                'aqi_range': '0-50',
                'color': '#00E400',
                'description': 'Air quality is satisfactory, and air pollution poses little or no risk.',
                'recommendations': [
                    'Enjoy outdoor activities',
                    'Open windows for ventilation',
                    'No special precautions needed'
                ],
                'sensitive_groups': []
            },
            'Moderate': {
                'category': 'Moderate',
                'aqi_range': '51-100',
                'color': '#FFFF00',
                'description': 'Air quality is acceptable. However, there may be a risk for some people who are unusually sensitive to air pollution.',
                'recommendations': [
                    'Most people can enjoy outdoor activities',
                    'Unusually sensitive people should consider reducing prolonged outdoor exertion'
                ],
                'sensitive_groups': [
                    'People with respiratory conditions',
                    'People with heart conditions',
                    'Children and elderly'
                ]
            },
            'Unhealthy for Sensitive Groups': {
                'category': 'Unhealthy for Sensitive Groups',
                'aqi_range': '101-150',
                'color': '#FF7E00',
                'description': 'Members of sensitive groups may experience health effects. The general public is less likely to be affected.',
                'recommendations': [
                    'Sensitive groups should reduce prolonged outdoor exertion',
                    'Consider wearing a mask outdoors',
                    'Keep windows closed during peak pollution hours'
                ],
                'sensitive_groups': [
                    'People with respiratory conditions like asthma',
                    'People with heart disease',
                    'Children and teenagers',
                    'Older adults',
                    'People who are active outdoors'
                ]
            },
            'Unhealthy': {
                'category': 'Unhealthy',
                'aqi_range': '151-200',
                'color': '#FF0000',
                'description': 'Everyone may begin to experience health effects; members of sensitive groups may experience more serious health effects.',
                'recommendations': [
                    'Everyone should reduce prolonged outdoor exertion',
                    'Sensitive groups should avoid outdoor activities',
                    'Wear N95 masks when going outside',
                    'Keep windows closed and use air purifiers',
                    'Stay hydrated'
                ],
                'sensitive_groups': [
                    'People with respiratory conditions',
                    'People with heart disease',
                    'Children and teenagers',
                    'Older adults',
                    'People who are active outdoors'
                ]
            },
            'Very Unhealthy': {
                'category': 'Very Unhealthy',
                'aqi_range': '201-300',
                'color': '#8F3F97',
                'description:': 'Health alert: Everyone may experience more serious health effects.',
                'recommendations': [
                    'Everyone should avoid outdoor exertion',
                    'Stay indoors with windows closed',
                    'Use air purifiers if available',
                    'Wear N95 masks if you must go outside',
                    'Seek medical attention if experiencing symptoms'
                ],
                'sensitive_groups': [
                    'Everyone is affected',
                    'Especially dangerous for sensitive groups'
                ]
            },
            'Hazardous': {
                'category': 'Hazardous',
                'aqi_range': '301-500',
                'color': '#7E0023',
                'description': 'Health warning of emergency conditions: everyone is at serious risk.',
                'recommendations': [
                    'Avoid all outdoor activities',
                    'Stay indoors with windows and doors closed',
                    'Use air purifiers and avoid indoor pollution sources',
                    'Wear N95 or P100 masks if you must go outside',
                    'Seek immediate medical attention for any symptoms',
                    'Consider evacuation if possible'
                ],
                'sensitive_groups': [
                    'Everyone is at serious risk',
                    'Emergency conditions'
                ]
            }
        }
        
        return advice_map.get(category, self._get_advice_by_category('Moderate'))
    
    def _get_all_advice(self):
        """Get health advice for all AQI categories"""
        return {
            'categories': [
                self._get_advice_by_category('Good'),
                self._get_advice_by_category('Moderate'),
                self._get_advice_by_category('Unhealthy for Sensitive Groups'),
                self._get_advice_by_category('Unhealthy'),
                self._get_advice_by_category('Very Unhealthy'),
                self._get_advice_by_category('Hazardous')
            ]
        }
