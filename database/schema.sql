-- Urban Air Quality Predictor Database Schema
-- PostgreSQL Database Creation Script

-- Drop existing tables if they exist (for clean setup)
DROP TABLE IF EXISTS alerts;
DROP TABLE IF EXISTS predictions;
DROP TABLE IF EXISTS aqi_history;
DROP TABLE IF EXISTS weather;
DROP TABLE IF EXISTS cities;

-- Create cities table
CREATE TABLE cities (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    country VARCHAR(100) NOT NULL,
    latitude DECIMAL(10, 8),
    longitude DECIMAL(11, 8),
    population INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for cities
CREATE INDEX idx_cities_name ON cities(name);
CREATE INDEX idx_cities_country ON cities(country);

-- Create weather table
CREATE TABLE weather (
    id SERIAL PRIMARY KEY,
    city_id INTEGER REFERENCES cities(id) ON DELETE CASCADE,
    temperature DECIMAL(5, 2),
    feels_like DECIMAL(5, 2),
    humidity INTEGER,
    wind_speed DECIMAL(5, 2),
    wind_direction INTEGER,
    wind_direction_cardinal VARCHAR(5),
    pressure DECIMAL(7, 2),
    visibility DECIMAL(5, 2),
    cloud_coverage INTEGER,
    weather_condition VARCHAR(50),
    weather_icon VARCHAR(10),
    sunrise BIGINT,
    sunset BIGINT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for weather
CREATE INDEX idx_weather_city_id ON weather(city_id);
CREATE INDEX idx_weather_timestamp ON weather(timestamp);
CREATE INDEX idx_weather_city_timestamp ON weather(city_id, timestamp);

-- Create aqi_history table
CREATE TABLE aqi_history (
    id SERIAL PRIMARY KEY,
    city_id INTEGER REFERENCES cities(id) ON DELETE CASCADE,
    aqi_value INTEGER NOT NULL,
    pm25 DECIMAL(8, 2),
    pm10 DECIMAL(8, 2),
    co DECIMAL(8, 2),
    no2 DECIMAL(8, 2),
    so2 DECIMAL(8, 2),
    o3 DECIMAL(8, 2),
    aqi_category VARCHAR(50),
    dominant_pollutant VARCHAR(20),
    data_source VARCHAR(50),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for aqi_history
CREATE INDEX idx_aqi_history_city_id ON aqi_history(city_id);
CREATE INDEX idx_aqi_history_timestamp ON aqi_history(timestamp);
CREATE INDEX idx_aqi_history_city_timestamp ON aqi_history(city_id, timestamp);
CREATE INDEX idx_aqi_history_aqi_value ON aqi_history(aqi_value);

-- Create predictions table
CREATE TABLE predictions (
    id SERIAL PRIMARY KEY,
    city_id INTEGER REFERENCES cities(id) ON DELETE CASCADE,
    predicted_aqi DECIMAL(8, 2) NOT NULL,
    prediction_date DATE NOT NULL,
    model_used VARCHAR(50) NOT NULL,
    model_version VARCHAR(50),
    confidence_score DECIMAL(5, 2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for predictions
CREATE INDEX idx_predictions_city_id ON predictions(city_id);
CREATE INDEX idx_predictions_prediction_date ON predictions(prediction_date);
CREATE INDEX idx_predictions_city_date ON predictions(city_id, prediction_date);
CREATE INDEX idx_predictions_model_used ON predictions(model_used);

-- Create alerts table
CREATE TABLE alerts (
    id SERIAL PRIMARY KEY,
    city_id INTEGER REFERENCES cities(id) ON DELETE CASCADE,
    alert_type VARCHAR(50) NOT NULL,
    severity VARCHAR(20) NOT NULL,
    message TEXT NOT NULL,
    aqi_threshold INTEGER,
    pollutant VARCHAR(20),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for alerts
CREATE INDEX idx_alerts_city_id ON alerts(city_id);
CREATE INDEX idx_alerts_is_active ON alerts(is_active);
CREATE INDEX idx_alerts_severity ON alerts(severity);
CREATE INDEX idx_alerts_type ON alerts(alert_type);

-- Create model_metadata table
CREATE TABLE model_metadata (
    id SERIAL PRIMARY KEY,
    model_name VARCHAR(100) NOT NULL,
    model_version VARCHAR(50) NOT NULL,
    model_type VARCHAR(50) NOT NULL,
    rmse DECIMAL(10, 4),
    mae DECIMAL(10, 4),
    r2_score DECIMAL(10, 4),
    training_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT FALSE,
    model_path VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for model_metadata
CREATE INDEX idx_model_metadata_name ON model_metadata(model_name);
CREATE INDEX idx_model_metadata_is_active ON model_metadata(is_active);
CREATE INDEX idx_model_metadata_type ON model_metadata(model_type);

-- Insert sample cities
INSERT INTO cities (name, country, latitude, longitude, population) VALUES
('Delhi', 'India', 28.6139, 77.2090, 32941000),
('Mumbai', 'India', 19.0760, 72.8777, 20411000),
('Bangalore', 'India', 12.9716, 77.5946, 12442000),
('Chennai', 'India', 13.0827, 80.2707, 11892000),
('Kolkata', 'India', 22.5726, 88.3639, 14904000),
('Hyderabad', 'India', 17.3850, 78.4867, 9735000),
('Pune', 'India', 18.5204, 73.8567, 6769000),
('Ahmedabad', 'India', 23.0225, 72.5714, 8450000),
('New York', 'USA', 40.7128, -74.0060, 8336817),
('Los Angeles', 'USA', 34.0522, -118.2437, 3979576),
('London', 'UK', 51.5074, -0.1278, 8982000),
('Paris', 'France', 48.8566, 2.3522, 2161000),
('Tokyo', 'Japan', 35.6762, 139.6503, 13960000),
('Beijing', 'China', 39.9042, 116.4074, 21540000),
('Sydney', 'Australia', -33.8688, 151.2093, 5312000);

-- Insert sample weather data
INSERT INTO weather (city_id, temperature, humidity, wind_speed, wind_direction, pressure, visibility, weather_condition, timestamp) VALUES
(1, 28.5, 65, 12.3, 180, 1013.2, 10.0, 'Haze', CURRENT_TIMESTAMP - INTERVAL '1 hour'),
(2, 32.1, 70, 8.5, 220, 1011.5, 8.5, 'Clear', CURRENT_TIMESTAMP - INTERVAL '2 hours'),
(3, 26.8, 60, 15.2, 200, 1014.0, 12.0, 'Partly Cloudy', CURRENT_TIMESTAMP - INTERVAL '3 hours'),
(4, 30.2, 75, 10.1, 190, 1012.8, 9.0, 'Cloudy', CURRENT_TIMESTAMP - INTERVAL '4 hours'),
(5, 29.5, 68, 11.8, 210, 1013.5, 10.5, 'Haze', CURRENT_TIMESTAMP - INTERVAL '5 hours');

-- Insert sample AQI history data
INSERT INTO aqi_history (city_id, aqi_value, pm25, pm10, co, no2, so2, o3, aqi_category, timestamp) VALUES
(1, 156, 85.3, 120.5, 2.1, 45.2, 12.8, 35.6, 'Unhealthy', CURRENT_TIMESTAMP - INTERVAL '1 day'),
(1, 142, 78.2, 110.3, 1.9, 42.1, 11.5, 32.4, 'Unhealthy for Sensitive Groups', CURRENT_TIMESTAMP - INTERVAL '2 days'),
(1, 168, 92.5, 135.2, 2.3, 48.7, 14.2, 38.9, 'Unhealthy', CURRENT_TIMESTAMP - INTERVAL '3 days'),
(2, 98, 45.6, 78.2, 1.2, 28.5, 8.3, 25.1, 'Moderate', CURRENT_TIMESTAMP - INTERVAL '1 day'),
(2, 85, 38.2, 65.4, 1.0, 24.3, 7.1, 22.8, 'Moderate', CURRENT_TIMESTAMP - INTERVAL '2 days'),
(3, 72, 32.1, 55.8, 0.9, 20.2, 6.5, 20.3, 'Moderate', CURRENT_TIMESTAMP - INTERVAL '1 day'),
(3, 65, 28.5, 48.2, 0.8, 18.1, 5.8, 18.9, 'Good', CURRENT_TIMESTAMP - INTERVAL '2 days'),
(4, 88, 40.3, 72.1, 1.1, 26.4, 7.8, 24.2, 'Moderate', CURRENT_TIMESTAMP - INTERVAL '1 day'),
(5, 125, 62.8, 95.4, 1.7, 35.6, 10.2, 29.8, 'Unhealthy for Sensitive Groups', CURRENT_TIMESTAMP - INTERVAL '1 day'),
(6, 58, 25.4, 42.3, 0.7, 15.8, 5.2, 16.5, 'Good', CURRENT_TIMESTAMP - INTERVAL '1 day');

-- Insert sample predictions
INSERT INTO predictions (city_id, predicted_aqi, prediction_date, model_used, model_version, confidence_score) VALUES
(1, 148.5, CURRENT_DATE + INTERVAL '1 day', 'Random Forest', 'v1.0', 0.85),
(1, 152.3, CURRENT_DATE + INTERVAL '2 days', 'Random Forest', 'v1.0', 0.82),
(1, 145.7, CURRENT_DATE + INTERVAL '3 days', 'Random Forest', 'v1.0', 0.79),
(2, 92.4, CURRENT_DATE + INTERVAL '1 day', 'LSTM', 'v1.0', 0.88),
(2, 88.6, CURRENT_DATE + INTERVAL '2 days', 'LSTM', 'v1.0', 0.85),
(3, 68.2, CURRENT_DATE + INTERVAL '1 day', 'Random Forest', 'v1.0', 0.90),
(3, 71.5, CURRENT_DATE + INTERVAL '2 days', 'Random Forest', 'v1.0', 0.87);

-- Insert sample alerts
INSERT INTO alerts (city_id, alert_type, severity, message, aqi_threshold, pollutant, is_active) VALUES
(1, 'High AQI', 'High', 'Air quality is unhealthy. Reduce outdoor activities.', 150, 'PM2.5', TRUE),
(1, 'Pollution Spike', 'Medium', 'PM2.5 levels are elevated. Consider wearing a mask.', 80, 'PM2.5', TRUE),
(5, 'Health Advisory', 'Medium', 'Sensitive groups should limit outdoor exposure.', 100, 'AQI', TRUE),
(2, 'Weather Alert', 'Low', 'High humidity may affect pollutant dispersion.', NULL, NULL, FALSE);

-- Insert sample model metadata
INSERT INTO model_metadata (model_name, model_version, model_type, rmse, mae, r2_score, is_active, model_path) VALUES
('aqi_predictor_rf', 'v1.0', 'Random Forest', 12.45, 9.82, 0.87, TRUE, 'ml/models/random_forest_model.pkl'),
('aqi_predictor_lr', 'v1.0', 'Linear Regression', 18.32, 14.56, 0.76, FALSE, 'ml/models/linear_regression_model.pkl'),
('aqi_predictor_lstm', 'v1.0', 'LSTM', 10.23, 8.15, 0.91, FALSE, 'ml/models/lstm_model.h5');

-- Create function to update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Create triggers for updated_at
CREATE TRIGGER update_cities_updated_at BEFORE UPDATE ON cities
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_alerts_updated_at BEFORE UPDATE ON alerts
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_model_metadata_updated_at BEFORE UPDATE ON model_metadata
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Grant permissions (adjust as needed for your setup)
-- GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO your_username;
-- GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO your_username;
