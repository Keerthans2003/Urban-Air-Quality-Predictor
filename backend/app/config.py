"""
Configuration module for Flask application
Handles environment variables and application settings
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Base configuration class"""
    
    # Flask settings
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    FLASK_DEBUG = os.getenv('FLASK_DEBUG', 'True') == 'True'
    
    # Database settings
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = os.getenv('DB_PORT', '5432')
    DB_NAME = os.getenv('DB_NAME', 'urban_air_quality')
    DB_USER = os.getenv('DB_USER', 'postgres')
    DB_PASSWORD = os.getenv('DB_PASSWORD', 'password')
    
    # Allow explicit database URL override, otherwise build from PostgreSQL settings
    raw_db_url = os.getenv('DATABASE_URL') or ''
    if raw_db_url.startswith('sqlite:///'):
        from pathlib import Path
        base_dir = Path(__file__).resolve().parents[1]
        sqlite_path = raw_db_url.replace('sqlite:///', '', 1)
        if sqlite_path and not sqlite_path.startswith('/'):
            raw_db_url = f"sqlite:///{(base_dir / sqlite_path).resolve()}"
    SQLALCHEMY_DATABASE_URI = raw_db_url or f'postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = False
    
    # API Keys
    OPENWEATHER_API_KEY = os.getenv('OPENWEATHER_API_KEY', '')
    OPENAQ_API_KEY = os.getenv('OPENAQ_API_KEY', '')
    WAQI_API_KEY = os.getenv('WAQI_API_KEY', '')  # Optional for higher rate limits
    
    # API URLs
    OPENWEATHER_BASE_URL = 'https://api.openweathermap.org/data/2.5'
    WAQI_BASE_URL = 'https://api.waqi.info'
    
    # ML Model settings
    MODEL_PATH = os.getenv('MODEL_PATH', 'ml/models')
    DATA_PATH = os.getenv('DATA_PATH', 'datasets')
    
    # CORS settings
    CORS_HEADERS = 'Content-Type'
    
    # Server settings
    BACKEND_PORT = int(os.getenv('BACKEND_PORT', 5000))
    FRONTEND_PORT = int(os.getenv('FRONTEND_PORT', 3000))
    
    # API settings
    OPENWEATHER_BASE_URL = 'https://api.openweathermap.org/data/2.5'
    OPENAQ_BASE_URL = 'https://api.openaq.org/v2'
    
    # AQI Categories (CPCB Standards)
    AQI_CATEGORIES = {
        'Good': {'range': (0, 50), 'color': '#00E400', 'description': 'Air quality is satisfactory, and air pollution poses little or no risk.'},
        'Satisfactory': {'range': (51, 100), 'color': '#FFFF00', 'description': 'Air quality is acceptable. However, there may be moderate health concern for a very small number of people who are unusually sensitive to air pollution.'},
        'Moderate': {'range': (101, 200), 'color': '#FF7E00', 'description': 'Members of sensitive groups may experience health effects. The general public is not likely to be affected.'},
        'Poor': {'range': (201, 300), 'color': '#FF0000', 'description': 'Everyone may begin to experience health effects; members of sensitive groups may experience more serious health effects.'},
        'Very Poor': {'range': (301, 400), 'color': '#8F3F97', 'description': 'Health warnings of emergency conditions. The entire population is more likely to be affected.'},
        'Severe': {'range': (401, 500), 'color': '#7E0023', 'description': 'Health alert: everyone may experience more serious health effects.'}
    }


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    SQLALCHEMY_ECHO = True


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    SQLALCHEMY_ECHO = False


class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}


def get_config(config_name=None):
    """Get configuration based on environment"""
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')
    return config.get(config_name, DevelopmentConfig)
