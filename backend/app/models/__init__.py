"""
Database models for the Urban Air Quality Predictor
Defines SQLAlchemy models for all database tables
"""

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Initialize SQLAlchemy
db = SQLAlchemy()


class City(db.Model):
    """City model representing cities in the database"""
    __tablename__ = 'cities'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    country = db.Column(db.String(100), nullable=False)
    latitude = db.Column(db.Numeric(10, 8))
    longitude = db.Column(db.Numeric(11, 8))
    population = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    weather_records = db.relationship('Weather', backref='city', lazy=True, cascade='all, delete-orphan')
    aqi_history = db.relationship('AQIHistory', backref='city', lazy=True, cascade='all, delete-orphan')
    predictions = db.relationship('Prediction', backref='city', lazy=True, cascade='all, delete-orphan')
    alerts = db.relationship('Alert', backref='city', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'country': self.country,
            'latitude': float(self.latitude) if self.latitude else None,
            'longitude': float(self.longitude) if self.longitude else None,
            'population': self.population,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }


class Weather(db.Model):
    """Weather model representing weather data"""
    __tablename__ = 'weather'
    
    id = db.Column(db.Integer, primary_key=True)
    city_id = db.Column(db.Integer, db.ForeignKey('cities.id'), nullable=False)
    temperature = db.Column(db.Numeric(5, 2))
    feels_like = db.Column(db.Numeric(5, 2))
    humidity = db.Column(db.Integer)
    wind_speed = db.Column(db.Numeric(5, 2))  # km/h
    wind_direction = db.Column(db.Integer)
    wind_direction_cardinal = db.Column(db.String(5))
    pressure = db.Column(db.Numeric(7, 2))
    visibility = db.Column(db.Numeric(5, 2))  # km
    cloud_coverage = db.Column(db.Integer)
    weather_condition = db.Column(db.String(50))
    weather_icon = db.Column(db.String(10))
    sunrise = db.Column(db.BigInteger)
    sunset = db.Column(db.BigInteger)
    weather_source = db.Column(db.String(50), default='OpenWeather Current API')  # Track weather source
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'city_id': self.city_id,
            'temperature': float(self.temperature) if self.temperature else None,
            'feels_like': float(self.feels_like) if self.feels_like else None,
            'humidity': self.humidity,
            'wind_speed': float(self.wind_speed) if self.wind_speed else None,  # km/h
            'wind_direction': self.wind_direction,
            'wind_direction_cardinal': self.wind_direction_cardinal,
            'pressure': float(self.pressure) if self.pressure else None,
            'visibility': float(self.visibility) if self.visibility else None,  # km
            'cloud_coverage': self.cloud_coverage,
            'weather_condition': self.weather_condition,
            'weather_icon': self.weather_icon,
            'sunrise': self.sunrise,
            'sunset': self.sunset,
            'weather_source': self.weather_source,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class AQIHistory(db.Model):
    """AQI History model representing historical AQI data"""
    __tablename__ = 'aqi_history'
    
    id = db.Column(db.Integer, primary_key=True)
    city_id = db.Column(db.Integer, db.ForeignKey('cities.id'), nullable=False)
    aqi_value = db.Column(db.Integer, nullable=False)
    pm25 = db.Column(db.Numeric(8, 2))
    pm10 = db.Column(db.Numeric(8, 2))
    co = db.Column(db.Numeric(8, 2))
    no2 = db.Column(db.Numeric(8, 2))
    so2 = db.Column(db.Numeric(8, 2))
    o3 = db.Column(db.Numeric(8, 2))
    aqi_category = db.Column(db.String(50))
    dominant_pollutant = db.Column(db.String(20))
    data_source = db.Column(db.String(50))  # Track where data came from
    aqi_source = db.Column(db.String(50))  # AQI provider: WAQI, Calculated, etc
    aqi_type = db.Column(db.String(50))  # Live from provider or Calculated
    pollutant_source = db.Column(db.String(50))  # Pollutant source: OpenWeather, etc
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'city_id': self.city_id,
            'aqi_value': self.aqi_value,
            'pm25': float(self.pm25) if self.pm25 else None,
            'pm10': float(self.pm10) if self.pm10 else None,
            'co': float(self.co) if self.co else None,
            'no2': float(self.no2) if self.no2 else None,
            'so2': float(self.so2) if self.so2 else None,
            'o3': float(self.o3) if self.o3 else None,
            'aqi_category': self.aqi_category,
            'dominant_pollutant': self.dominant_pollutant,
            'data_source': self.data_source,
            'aqi_source': self.aqi_source,
            'aqi_type': self.aqi_type,
            'pollutant_source': self.pollutant_source,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Prediction(db.Model):
    """Prediction model representing AQI predictions"""
    __tablename__ = 'predictions'
    
    id = db.Column(db.Integer, primary_key=True)
    city_id = db.Column(db.Integer, db.ForeignKey('cities.id'), nullable=False)
    predicted_aqi = db.Column(db.Numeric(8, 2), nullable=False)
    prediction_date = db.Column(db.Date, nullable=False)
    model_used = db.Column(db.String(50), nullable=False)
    model_version = db.Column(db.String(50))
    confidence_score = db.Column(db.Numeric(5, 2))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'city_id': self.city_id,
            'predicted_aqi': float(self.predicted_aqi) if self.predicted_aqi else None,
            'prediction_date': self.prediction_date.isoformat() if self.prediction_date else None,
            'model_used': self.model_used,
            'model_version': self.model_version,
            'confidence_score': float(self.confidence_score) if self.confidence_score else None,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Alert(db.Model):
    """Alert model representing pollution alerts"""
    __tablename__ = 'alerts'
    
    id = db.Column(db.Integer, primary_key=True)
    city_id = db.Column(db.Integer, db.ForeignKey('cities.id'), nullable=False)
    alert_type = db.Column(db.String(50), nullable=False)
    severity = db.Column(db.String(20), nullable=False)
    message = db.Column(db.Text, nullable=False)
    aqi_threshold = db.Column(db.Integer)
    pollutant = db.Column(db.String(20))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'city_id': self.city_id,
            'alert_type': self.alert_type,
            'severity': self.severity,
            'message': self.message,
            'aqi_threshold': self.aqi_threshold,
            'pollutant': self.pollutant,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }


class ModelMetadata(db.Model):
    """ModelMetadata model representing ML model information"""
    __tablename__ = 'model_metadata'
    
    id = db.Column(db.Integer, primary_key=True)
    model_name = db.Column(db.String(100), nullable=False)
    model_version = db.Column(db.String(50), nullable=False)
    model_type = db.Column(db.String(50), nullable=False)
    rmse = db.Column(db.Numeric(10, 4))
    mae = db.Column(db.Numeric(10, 4))
    r2_score = db.Column(db.Numeric(10, 4))
    training_date = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=False)
    model_path = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'model_name': self.model_name,
            'model_version': self.model_version,
            'model_type': self.model_type,
            'rmse': float(self.rmse) if self.rmse else None,
            'mae': float(self.mae) if self.mae else None,
            'r2_score': float(self.r2_score) if self.r2_score else None,
            'training_date': self.training_date.isoformat() if self.training_date else None,
            'is_active': self.is_active,
            'model_path': self.model_path,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
