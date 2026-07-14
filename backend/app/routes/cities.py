from flask_restful import Resource
from app.utils.database import get_all_cities


class CitiesResource(Resource):
    """Return list of supported cities from DB"""

    def get(self):
        try:
            cities = get_all_cities()
            return {
                'success': True,
                'data': [c.to_dict() for c in cities]
            }, 200
        except Exception as e:
            return {'success': False, 'error': 'Failed to load cities'}, 500
