"""
Flask application factory
Initializes the Flask application with all extensions and blueprints
"""

from flask import Flask
from flask_cors import CORS
from flask_restful import Api
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import logging
import os

from app.config import get_config
from app.utils.database import init_db
from app.utils.scheduler import start_scheduler


def create_app(config_name=None):
    """
    Application factory function
    Creates and configures the Flask application
    
    Args:
        config_name: Configuration name (development, production, testing)
    
    Returns:
        Flask application instance
    """
    app = Flask(__name__)
    
    # Load configuration
    config = get_config(config_name)
    app.config.from_object(config)
    
    # Initialize extensions
    # In development allow the frontend dev server origin(s); in debug mode allow all localhost origins for convenience
    if app.config.get('DEBUG'):
        CORS(app, resources={
            r"/api/*": {
                "origins": "*",
                "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
                "allow_headers": ["Content-Type", "Authorization"]
            }
        })
    else:
        CORS(app, resources={
            r"/api/*": {
                "origins": [f"http://localhost:{config.FRONTEND_PORT}", f"http://127.0.0.1:{config.FRONTEND_PORT}"],
                "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
                "allow_headers": ["Content-Type", "Authorization"]
            }
        })
    
    # Initialize API
    api = Api(app)
    
    # Setup logging
    setup_logging(app)
    
    # Register blueprints
    register_blueprints(app, api)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Health check endpoint
    @app.route('/health')
    def health_check():
        return {'status': 'healthy', 'message': 'Urban Air Quality Predictor API is running'}, 200
    
    return app


def setup_app(app):
    """Perform post-creation setup: DB init and scheduler start"""
    # Initialize database tables
    init_db(app)

    # Start background scheduler for live data refresh (if configured)
    try:
        start_scheduler(app)
    except Exception:
        app.logger.warning('Scheduler not started')


def setup_logging(app):
    """Setup application logging"""
    log_level = logging.DEBUG if app.config['DEBUG'] else logging.INFO
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    app.logger.setLevel(log_level)
    app.logger.info('Urban Air Quality Predictor API initialized')


def register_blueprints(app, api):
    """Register API blueprints"""
    from app.routes.aqi import AQIResource, AQIHistoryResource, AQIPredictionResource
    from app.routes.weather import WeatherResource
    from app.routes.health import HealthAdviceResource
    from app.routes.alerts import AlertsResource
    from app.routes.cities import CitiesResource
    
    # AQI endpoints
    api.add_resource(AQIResource, '/api/aqi/current')
    api.add_resource(AQIHistoryResource, '/api/aqi/historical')
    api.add_resource(AQIPredictionResource, '/api/aqi/predict')
    
    # Weather endpoint
    api.add_resource(WeatherResource, '/api/weather')
    
    # Health advice endpoint
    api.add_resource(HealthAdviceResource, '/api/health/advice')
    
    # Alerts endpoint
    api.add_resource(AlertsResource, '/api/alerts')
    # Cities endpoint
    api.add_resource(CitiesResource, '/api/cities')
    
    app.logger.info('API routes registered')


def register_error_handlers(app):
    """Register error handlers"""
    
    @app.errorhandler(404)
    def not_found(error):
        return {'error': 'Not found', 'message': 'The requested resource was not found'}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        app.logger.error(f'Server error: {error}')
        return {'error': 'Internal server error', 'message': 'An unexpected error occurred'}, 500
    
    @app.errorhandler(400)
    def bad_request(error):
        return {'error': 'Bad request', 'message': str(error)}, 400
    
    @app.errorhandler(Exception)
    def handle_exception(error):
        app.logger.error(f'Unhandled exception: {error}')
        return {'error': 'Internal server error', 'message': str(error)}, 500
