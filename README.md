# Urban Air Quality Predictor

A comprehensive full-stack application for monitoring, predicting, and analyzing urban air quality using machine learning with live data integration from official CPCB monitoring stations across India.

## 🎯 Project Agenda

### Primary Objectives
- **Real-time Air Quality Monitoring**: Provide accurate, live AQI data for Indian cities using official CPCB monitoring stations
- **Weather Integration**: Display comprehensive weather data with accurate wind speed measurements
- **Pollutant Tracking**: Monitor key pollutants (PM2.5, PM10, NO₂, SO₂, O₃, CO) with health-based standards
- **Predictive Analytics**: Use machine learning models to forecast air quality trends
- **Health Recommendations**: Provide actionable health advice based on current air quality conditions
- **Alert System**: Generate pollution alerts for sensitive populations

### Data Strategy
- **Primary Source**: mugilu.live API (Free CPCB live data - no API key required)
- **Fallback Sources**: WAQI API (with token), OpenWeather Air Pollution API
- **Coverage**: 190+ Indian cities including all state capitals and major metropolitan areas
- **Standards**: CPCB (Central Pollution Control Board) AQI calculation methodology
- **Accuracy**: Real-time data from official government monitoring stations

### Technical Goals
- **Accuracy**: Match official CPCB monitoring station values
- **Reliability**: Multi-source fallback mechanisms for data availability
- **Performance**: Fast API responses with efficient caching
- **Scalability**: Support for additional cities and data sources
- **Transparency**: Show data sources and monitoring station information

## 🚀 Features

### Core Features
- **Live AQI Monitoring**: Real-time air quality data from CPCB stations
- **Comprehensive Weather**: Temperature, humidity, wind speed (km/h), pressure, visibility
- **Pollutant Breakdown**: PM2.5, PM10, NO₂, SO₂, O₃, CO with units
- **Historical Trends**: AQI history with time-series analysis
- **ML Predictions**: Multiple model forecasts with confidence scores
- **Health Recommendations**: Personalized advice based on AQI categories
- **Pollution Alerts**: Automatic alerts for sensitive groups
- **Station Information**: Display monitoring station names and data sources

### User Experience
- **City Selection**: 190+ Indian cities with search functionality
- **Visual Indicators**: Color-coded AQI categories (Good to Severe)
- **Interactive Charts**: Historical trends and prediction visualizations
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Dark Mode**: Eye-friendly interface for night usage
- **Real-time Updates**: Automatic data refresh every 5 minutes

## 🛠️ Technology Stack

### Frontend
- **React.js** - UI framework for component-based architecture
- **Tailwind CSS** - Utility-first CSS framework for styling
- **React Router** - Client-side routing for navigation
- **Axios** - HTTP client for API requests
- **Chart.js** - Interactive data visualization
- **Lucide React** - Modern icon library

### Backend
- **Python 3.8+** - Core programming language
- **Flask** - Web framework for REST API
- **Flask-RESTful** - RESTful API extension
- **Flask-CORS** - Cross-origin resource sharing
- **SQLAlchemy** - ORM for database operations
- **Flask-SQLAlchemy** - Flask-SQLAlchemy integration
- **APScheduler** - Background task scheduling

### Database
- **SQLite** - Default database (development)
- **PostgreSQL** - Production database option
- **SQLAlchemy ORM** - Database abstraction layer

### Machine Learning
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Scikit-learn** - Machine learning algorithms
- **TensorFlow/Keras** - Deep learning (LSTM models)
- **Joblib** - Model serialization
- **XGBoost** - Gradient boosting framework

### Data Sources
- **mugilu.live API** - Free CPCB live data (primary source)
- **WAQI API** - World Air Quality Index (fallback)
- **OpenWeather API** - Weather and pollution data (fallback)
- **CPCB Monitoring** - Official Indian government stations

### Development Tools
- **Git** - Version control
- **pip** - Python package management
- **npm** - Node.js package management
- **Virtual Environment** - Python environment isolation

## Architecture

### System Overview

The Urban Air Quality Predictor follows a **three-tier architecture**:

```
┌─────────────────┐         ┌─────────────────┐         ┌─────────────────┐
│   Frontend      │         │    Backend      │         │   Data Sources  │
│   (React)       │◄────────┤   (Flask API)   │◄────────┤   External APIs  │
│                 │  HTTP   │                 │  HTTP   │                 │
│ - Dashboard     │         │ - API Routes    │         │ - mugilu.live   │
│ - City Details  │         │ - Data Fetcher  │         │ - WAQI API      │
│ - Predictions   │         │ - ML Models     │         │ - OpenWeather   │
│ - About         │         │ - Database ORM  │         │ - CPCB Stations │
└─────────────────┘         └─────────────────┘         └─────────────────┘
                                      │
                                      ▼
                              ┌─────────────────┐
                              │   Database      │
                              │   (SQLite/PG)   │
                              │                 │
                              │ - Cities        │
                              │ - AQI History   │
                              │ - Weather Data  │
                              │ - Predictions   │
                              └─────────────────┘
```

### Data Flow

1. **User Request**: Frontend sends API request to Flask backend
2. **Data Fetching**: Backend fetches live data from multiple sources:
   - Primary: mugilu.live (CPCB monitoring stations)
   - Fallback: WAQI API, OpenWeather API
3. **Data Processing**: 
   - AQI calculation using CPCB standards
   - Weather data normalization
   - Pollutant unit conversion
4. **ML Prediction**: Optional forecasting using trained models
5. **Response**: Processed data returned to frontend for visualization

### Component Architecture

**Frontend Components**
- `AQIContext`: Global state management for AQI data
- `CitySelector`: City dropdown with search
- `AQICard`: AQI display with category colors
- `WeatherCard`: Weather information display
- `Chart`: Historical data visualization
- `PollutantCard`: Individual pollutant breakdown

**Backend Modules**
- `api_fetcher.py`: Multi-source data fetching with fallback
- `aqi_calculator.py`: CPCB AQI calculation methodology
- `database.py`: Database operations and models
- `routes/`: RESTful API endpoints
- `helpers.py`: Utility functions for data processing

**ML Pipeline**
- `data_preprocessing.py`: Data cleaning and normalization
- `feature_engineering.py`: Temporal and weather feature extraction
- `train.py`: Model training and evaluation
- `predict.py`: Prediction interface

### API Integration Strategy

**Priority Order for Data Sources:**
1. **mugilu.live** (Primary) - Free CPCB data, no API key required
2. **WAQI API** (Secondary) - International coverage, requires token
3. **OpenWeather API** (Tertiary) - Weather and pollution data, requires API key

**City Name Matching:**
- Comprehensive city name variations (100+ variations)
- Historical names and regional spellings
- Coordinate-based fallback for unmatched cities

## Project Structure

```
urban-air-quality-predictor/
├── frontend/                 # React frontend application
│   ├── public/               # Static assets
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   ├── pages/           # Page components
│   │   ├── services/        # API service layer
│   │   ├── utils/           # Utility functions
│   │   ├── contexts/        # React context providers
│   │   ├── App.js           # Main app component
│   │   └── index.js         # Entry point
│   ├── package.json         # Node dependencies
│   └── tailwind.config.js   # Tailwind configuration
├── backend/                  # Flask backend API
│   ├── app/
│   │   ├── __init__.py      # Flask app factory
│   │   ├── config.py        # Configuration settings
│   │   ├── models/          # Database models
│   │   ├── routes/          # API endpoints
│   │   ├── utils/           # Helper functions
│   │   │   ├── aqi_calculator.py # CPCB AQI calculation
│   │   │   ├── api_fetcher.py   # Data source integration
│   │   │   ├── database.py      # Database operations
│   │   │   └── helpers.py       # Utility functions
│   ├── run.py              # Development server
│   ├── wsgi.py             # Production WSGI
│   └── add_indian_cities.py # City database population
├── database/                 # Database schema
│   └── schema.sql          # SQL schema definition
├── ml/                       # Machine learning module
│   ├── data_preprocessing.py # Data cleaning
│   ├── feature_engineering.py # Feature extraction
│   ├── models/              # ML models
│   │   ├── linear_regression.py
│   │   ├── random_forest.py
│   │   └── lstm.py
│   ├── train.py            # Model training
│   └── predict.py          # Prediction interface
├── datasets/                 # Data storage
│   └── aqi_data.csv        # Historical AQI data
├── docs/                     # Documentation
│   ├── api_documentation.md # API reference
│   └── setup_guide.md      # Setup instructions
├── scripts/                  # Automation scripts
│   ├── setup_backend.ps1   # Windows setup
│   ├── setup_backend.sh    # Linux/Mac setup
│   ├── run_backend.ps1     # Windows run
│   └── run_backend.sh      # Linux/Mac run
├── requirements.txt          # Python dependencies
├── package.json              # Root package.json
└── README.md                # This file
```

## Prerequisites

- **Python 3.8+** - Backend development
- **Node.js 16+** - Frontend development
- **SQLite** - Default database (included)
- **PostgreSQL 12+** - Optional production database
- **pip** - Python package manager
- **npm** - Node.js package manager
- **Git** - Version control

## Installation

### Quick Start (Windows PowerShell)

```powershell
# Clone and navigate to project
cd "c:/Users/Keerthan s/OneDrive/Documents/Desktop/Urban Air Quality Predictor"

# Setup backend (creates venv, installs deps, copies .env)
.\scripts\setup_backend.ps1

# Edit .env with your configuration
# Add OpenWeather API key if desired

# Run backend
.\scripts\run_backend.ps1
```

### Manual Installation

#### 1. Clone the Repository
```bash
cd "c:/Users/Keerthan s/OneDrive/Documents/Desktop/Urban Air Quality Predictor"
```

#### 2. Backend Setup
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# On Linux/Mac
# source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Copy environment variables
copy .env.example .env
# On Linux/Mac: cp .env.example .env
```

#### 3. Configure Environment

Edit `.env` file with your settings:
```env
# Database Configuration (SQLite default)
DB_TYPE=sqlite
DB_PATH=app_local.db

# For PostgreSQL (optional)
# DB_TYPE=postgresql
# DB_HOST=localhost
# DB_PORT=5432
# DB_NAME=urban_air_quality
# DB_USER=your_username
# DB_PASSWORD=your_password

# API Keys (Optional - mugilu.live is free)
OPENWEATHER_API_KEY=your_openweather_api_key
WAQI_API_KEY=your_waqi_api_key

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your_secret_key_here

# ML Configuration
MODEL_PATH=ml/models
DATA_PATH=datasets
```

#### 4. Add Cities to Database
```bash
# Add 190+ Indian cities with coordinates
cd backend
python add_indian_cities.py
```

#### 5. Frontend Setup
```bash
cd frontend

# Install npm dependencies
npm install
```

#### 6. Train ML Models (Optional)
```bash
cd ../ml
python train.py
```

## Running the Application

### Start Backend Server

```bash
# Activate virtual environment
venv\Scripts\activate

# Run Flask server
cd backend
python run.py
```

Backend runs on `http://localhost:5000`

### Start Frontend Server

```bash
cd frontend
npm start
```

Frontend runs on `http://localhost:3000`

### Quick Start Scripts

**Windows:**
```powershell
# Backend
.\scripts\run_backend.ps1
```

**Linux/Mac:**
```bash
# Backend
./scripts/run_backend.sh
```

## Configuration

### Database Configuration

**SQLite (Default - Development)**
```env
DB_TYPE=sqlite
DB_PATH=app_local.db
```

**PostgreSQL (Production)**
```env
DB_TYPE=postgresql
DB_HOST=localhost
DB_PORT=5432
DB_NAME=urban_air_quality
DB_USER=your_username
DB_PASSWORD=your_password
```

### API Configuration

**mugilu.live (Primary - Free)**
- No configuration required
- Automatically used for Indian cities
- CPCB official monitoring data

**OpenWeather API (Optional Fallback)**
```env
OPENWEATHER_API_KEY=your_api_key_here
```
- Sign up at: https://openweathermap.org/api
- Free tier: 1,000 calls/day
- Used for weather and fallback pollution data

**WAQI API (Optional Fallback)**
```env
WAQI_API_KEY=your_token_here
```
- Sign up at: https://waqi.info/
- Free token available
- Used for international cities and fallback

### Flask Configuration

```env
FLASK_ENV=development              # or production
FLASK_DEBUG=True                  # Set to False in production
SECRET_KEY=your_secret_key_here   # Generate a secure random key
```

### Machine Learning Configuration

```env
MODEL_PATH=ml/models              # Path to saved ML models
DATA_PATH=datasets                # Path to training data
```

### Frontend Configuration

**API Base URL (frontend/src/services/api.js)**
```javascript
const API_BASE_URL = 'http://localhost:5000/api';
```

**Environment Variables (Optional)**
```env
REACT_APP_API_URL=http://localhost:5000/api
```

## Environment Variables

### API Key Setup

**mugilu.live (Free - No API Key Required)**
- Primary data source for Indian cities
- CPCB official monitoring data
- No registration needed

**OpenWeather API (Optional - Fallback)**
- Sign up: https://openweathermap.org/api
- Free tier available
- Used for weather and fallback pollution data

**WAQI API (Optional - Fallback)**
- Sign up: https://waqi.info/
- Free token available
- Used for international cities and fallback

## API Documentation

### Base URL
```
http://localhost:5000/api
```

### AQI Endpoints

#### Get Current AQI
```http
GET /api/aqi/current?city={city_name}
```

**Parameters:**
- `city_name` (string, required): Name of the city

**Response:**
```json
{
  "success": true,
  "data": {
    "city": "Bengaluru",
    "aqi": 57,
    "aqi_category": {
      "name": "Satisfactory",
      "color": "#FFFF00",
      "description": "Air quality is acceptable...",
      "health_advice": "Sensitive individuals should..."
    },
    "pm25": 25.3,
    "pm10": 56.93,
    "co": 0.45,
    "no2": 21.5,
    "so2": 8.2,
    "o3": 18.7,
    "timestamp": "2026-07-14T16:38:40.811Z",
    "source": "mugilu.live (airnet) - CPCB Monitoring"
  },
  "aqi_source": "mugilu.live (airnet) - CPCB Monitoring",
  "pollutant_source": "OpenWeather Air Pollution API",
  "aqi_type": "Live from provider",
  "last_updated": "2026-07-14T16:38:40.811Z"
}
```

#### Get Historical AQI
```http
GET /api/aqi/historical?city={city_name}&days={days}
```

**Parameters:**
- `city_name` (string, required): Name of the city
- `days` (integer, optional): Number of days (default: 7)

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "aqi_value": 57,
      "timestamp": "2026-07-14T16:38:40.811Z",
      "city": "Bengaluru"
    }
  ]
}
```

#### Get AQI Predictions
```http
GET /api/aqi/predict?city={city_name}&days={days}
```

**Parameters:**
- `city_name` (string, required): Name of the city
- `days` (integer, optional): Number of days to predict (default: 7)

**Response:**
```json
{
  "success": true,
  "data": {
    "city": "Bengaluru",
    "predictions": [
      {
        "date": "2026-07-15",
        "predicted_aqi": 62,
        "confidence": 0.85
      }
    ],
    "model_used": "Random Forest",
    "model_accuracy": 0.92
  }
}
```

### Weather Endpoints

#### Get Current Weather
```http
GET /api/weather?city={city_name}
```

**Parameters:**
- `city_name` (string, required): Name of the city

**Response:**
```json
{
  "success": true,
  "data": {
    "city": "Bengaluru",
    "temperature": 27.5,
    "humidity": 65,
    "wind_speed": 12.3,
    "wind_direction": 180,
    "pressure": 1013,
    "visibility": 10,
    "weather_description": "clear sky",
    "timestamp": "2026-07-14T16:38:40.811Z",
    "source": "mugilu.live (Open-Meteo)"
  }
}
```

### Health Endpoints

#### Get Health Advice
```http
GET /api/health/advice?aqi={aqi_value}
```

**Parameters:**
- `aqi_value` (integer, required): AQI value

**Response:**
```json
{
  "success": true,
  "data": {
    "aqi_value": 57,
    "category": "Satisfactory",
    "health_advice": "Sensitive individuals should consider reducing prolonged outdoor exertion.",
    "sensitive_groups": ["People with respiratory diseases", "Children", "Elderly"],
    "recommended_actions": ["Limit outdoor activities", "Use air purifiers", "Wear masks outdoors"]
  }
}
```

#### Get Pollution Alerts
```http
GET /api/alerts?city={city_name}
```

**Parameters:**
- `city_name` (string, required): Name of the city

**Response:**
```json
{
  "success": true,
  "data": {
    "city": "Bengaluru",
    "alerts": [
      {
        "type": "AQI Warning",
        "severity": "moderate",
        "message": "AQI levels are elevated. Sensitive groups should take precautions.",
        "timestamp": "2026-07-14T16:38:40.811Z"
      }
    ],
    "active_alerts": 1
  }
}
```

### City Endpoints

#### Get All Cities
```http
GET /api/cities
```

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "name": "Bengaluru",
      "country": "India",
      "latitude": 12.9716,
      "longitude": 77.5946
    }
  ],
  "total": 190
}
```

#### Get City Details
```http
GET /api/cities/{city_id}
```

**Parameters:**
- `city_id` (integer, required): City ID

**Response:**
```json
{
  "success": true,
  "data": {
    "id": 1,
    "name": "Bengaluru",
    "country": "India",
    "latitude": 12.9716,
    "longitude": 77.5946,
    "population": 8443675,
    "created_at": "2026-07-13T14:16:49.724823",
    "updated_at": "2026-07-13T14:16:49.724833"
  }
}
```

### Prediction Endpoints

#### Train ML Models
```http
GET /api/predict/train
```

**Response:**
```json
{
  "success": true,
  "message": "Model training started",
  "training_id": "train_123456",
  "estimated_time": "15 minutes"
}
```

#### Get Training Status
```http
GET /api/predict/status
```

**Response:**
```json
{
  "success": true,
  "data": {
    "status": "completed",
    "training_id": "train_123456",
    "model_accuracy": 0.92,
    "model_used": "Random Forest",
    "training_time": "12 minutes"
  }
}
```

### Error Responses

All endpoints return consistent error responses:

```json
{
  "success": false,
  "error": {
    "code": "CITY_NOT_FOUND",
    "message": "City not found in database",
    "details": "The requested city 'UnknownCity' does not exist in our database."
  }
}
```

**Common Error Codes:**
- `CITY_NOT_FOUND`: City not in database
- `API_ERROR`: External API failure
- `INVALID_PARAMETERS`: Invalid request parameters
- `SERVER_ERROR`: Internal server error

## Machine Learning Models

### Model Architecture

The application uses multiple ML models for AQI prediction:

1. **Linear Regression** - Baseline model for comparison
2. **Random Forest Regression** - Ensemble method for non-linear patterns
3. **LSTM (Long Short-Term Memory)** - Deep learning for time-series forecasting
4. **XGBoost** - Gradient boosting for improved accuracy

### Model Evaluation

Models are evaluated using:
- **RMSE** (Root Mean Square Error) - Measures prediction accuracy
- **MAE** (Mean Absolute Error) - Average absolute error
- **R² Score** - Coefficient of determination
- **Training Time** - Computational efficiency

### Model Selection

The best-performing model is automatically selected based on:
- Lowest RMSE on validation set
- Computational efficiency
- Prediction stability

### Training Process

```bash
cd ml
python train.py
```

Training includes:
- Data preprocessing and cleaning
- Feature engineering (temporal, weather, lag features)
- Model training with cross-validation
- Hyperparameter optimization
- Model serialization for deployment

## Testing

### Test Backend API

```bash
# Test current AQI endpoint
curl http://localhost:5000/api/aqi/current?city=Delhi

# Test weather endpoint
curl http://localhost:5000/api/weather?city=Delhi

# Test prediction endpoint
curl http://localhost:5000/api/aqi/predict?city=Delhi&days=7

# Test cities endpoint
curl http://localhost:5000/api/cities
```

### Test Data Sources

```bash
# Test all data sources
cd "Urban Air Quality Predictor"
python test_data_sources.py
```

### Test Frontend

Open `http://localhost:3000` in your browser and:
1. Select a city from the dropdown
2. View current AQI and weather data
3. Check historical trends
4. Test predictions
5. Verify health recommendations

## Troubleshooting
### Database Issues
- **SQLite**: Check file permissions for `app_local.db`
- **PostgreSQL**: Ensure PostgreSQL is running and credentials are correct
- **Migration**: Run `python add_indian_cities.py` to populate cities

### Data Source Issues
- **mugilu.live**: Free service, no API key needed
- **OpenWeather**: Check API key in `.env` file
- **WAQI**: Verify token is valid if using as fallback
- **Network**: Check internet connection for API calls

### ML Model Issues
- **Dataset**: Ensure `datasets/aqi_data.csv` exists
- **Dependencies**: Verify all ML packages are installed
- **Memory**: LSTM models require sufficient RAM
- **Training**: Check logs for training errors

### Frontend Issues
- **Dependencies**: Run `npm install` in frontend directory
- **API Connection**: Ensure backend is running on port 5000
- **CORS**: Check Flask-CORS configuration
- **Build**: Clear cache and rebuild if needed

## Automation Scripts

### Windows PowerShell

```powershell
# Setup backend (create venv, install deps, copy .env)
.\scripts\setup_backend.ps1

# Run backend server
.\scripts\run_backend.ps1
```

### Linux/macOS

```bash
# Setup backend (create venv, install deps, copy .env)
./scripts/setup_backend.sh

# Run backend server
./scripts/run_backend.sh
```

### Manual Setup

If scripts don't work, follow the manual installation steps above.

## Data Sources & Accuracy

### Primary Data Source
- **mugilu.live API** - Free CPCB live data
- **Coverage**: 190+ Indian cities
- **Update Frequency**: Every 15 minutes
- **Accuracy**: Matches official CPCB monitoring stations
- **No API Key Required**: Free service

### Fallback Sources
- **WAQI API** - International coverage
- **OpenWeather API** - Weather and pollution data
- **Coordinate-based fetching** - For cities without direct monitoring

### CPCB Standards
- **AQI Calculation**: CPCB (Central Pollution Control Board) methodology
- **Pollutant Units**: µg/m³ for most pollutants, mg/m³ for CO
- **Categories**: Good (0-50), Satisfactory (51-100), Moderate (101-200), Poor (201-300), Very Poor (301-400), Severe (401-500)
- **Health-based**: Standards aligned with WHO guidelines

### City Coverage

**State Capitals (28)**: Bengaluru, Mumbai, Chennai, Kolkata, Hyderabad, New Delhi, Jaipur, Lucknow, Bhopal, Patna, etc.

**Union Territories (7)**: Chandigarh, Puducherry, Delhi, etc.

**Major Metropolitan Cities**: Ahmedabad, Pune, Surat, Kanpur, Nagpur, Indore, Thane, etc.

**Total Coverage**: 190+ cities across India

## Project Status

### Completed Features
- ✅ Live AQI data from CPCB stations
- ✅ Accurate weather data with wind speed correction
- ✅ 190+ Indian cities in database
- ✅ Multi-source data fetching with fallback
- ✅ CPCB AQI calculation standards
- ✅ Historical AQI tracking
- ✅ ML prediction models
- ✅ Health recommendations
- ✅ Pollution alerts
- ✅ Responsive frontend design
- ✅ Dark mode support

### Future Enhancements
- 🔄 Real-time WebSocket updates
- 🔄 Mobile app development
- 🔄 International city expansion
- 🔄 Advanced ML models
- 🔄 User authentication
- 🔄 Personalized alerts
- 🔄 Data export functionality

## Contributing

This is a complete project ready for local development and testing. For contributions:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

MIT License - Feel free to use this project for learning and development.

## Documentation

- **API Documentation**: `docs/api_documentation.md`
- **Setup Guide**: `docs/setup_guide.md`
- **Data Source Report**: `DATA_SOURCE_REDESIGN_REPORT.md`
- **Live AQI Guide**: `GET_LIVE_AQI_DATA.md`

## Support

For issues and questions:
1. Check the documentation in `docs/` folder
2. Review troubleshooting section
3. Check API key configuration
4. Verify data source connectivity

---

**Built with ❤️ for cleaner air and healthier cities**

*Data Sources: CPCB (Govt. of India) via mugilu.live · Open-Meteo · WAQI · OpenWeather*
