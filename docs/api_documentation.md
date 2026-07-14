# Urban Air Quality Predictor API Documentation

## Base URL
```
http://localhost:5000
```

## Authentication
Currently, no authentication is required for API endpoints. In production, implement API key authentication or OAuth.

## Endpoints

### Health Check
Check if the API is running.

**Endpoint:** `GET /health`

**Response:**
```json
{
  "status": "healthy",
  "message": "Urban Air Quality Predictor API is running"
}
```

---

### AQI Endpoints

#### Get Current AQI
Get the current Air Quality Index for a specific city.

**Endpoint:** `GET /api/aqi/current`

**Query Parameters:**
- `city` (string, required): Name of the city

**Example Request:**
```
GET /api/aqi/current?city=Delhi
```

**Success Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "city": {
      "id": 1,
      "name": "Delhi",
      "country": "India",
      "latitude": 28.6139,
      "longitude": 77.2090,
      "population": 32941000
    },
    "aqi": {
      "id": 1,
      "city_id": 1,
      "aqi_value": 156,
      "pm25": 85.3,
      "pm10": 120.5,
      "co": 2.1,
      "no2": 45.2,
      "so2": 12.8,
      "o3": 35.6,
      "aqi_category": "Unhealthy",
      "timestamp": "2024-01-01T12:00:00"
    },
    "category": {
      "name": "Unhealthy",
      "color": "#FF0000",
      "description": "Everyone may begin to experience health effects"
    }
  },
  "source": "Database"
}
```

**Error Response (404 Not Found):**
```json
{
  "success": false,
  "error": "City not found"
}
```

---

#### Get Historical AQI
Get historical AQI data for a city.

**Endpoint:** `GET /api/aqi/historical`

**Query Parameters:**
- `city` (string, required): Name of the city
- `days` (integer, optional): Number of days of history (default: 30)

**Example Request:**
```
GET /api/aqi/historical?city=Delhi&days=30
```

**Success Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "city": {
      "id": 1,
      "name": "Delhi",
      "country": "India"
    },
    "history": [
      {
        "id": 1,
        "city_id": 1,
        "aqi_value": 156,
        "pm25": 85.3,
        "pm10": 120.5,
        "aqi_category": "Unhealthy",
        "timestamp": "2024-01-01T12:00:00"
      }
    ],
    "count": 30
  }
}
```

---

#### Get AQI Prediction
Get AQI predictions for a city using ML models.

**Endpoint:** `GET /api/aqi/predict`

**Query Parameters:**
- `city` (string, required): Name of the city
- `days` (integer, optional): Number of days to predict (default: 7)

**Example Request:**
```
GET /api/aqi/predict?city=Delhi&days=7
```

**Success Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "city": {
      "id": 1,
      "name": "Delhi",
      "country": "India"
    },
    "predictions": [
      {
        "date": "2024-01-08",
        "predicted_aqi": 148.5,
        "category": "Unhealthy",
        "confidence": 0.85
      }
    ],
    "days": 7
  }
}
```

---

### Weather Endpoints

#### Get Weather
Get current weather data for a city.

**Endpoint:** `GET /api/weather`

**Query Parameters:**
- `city` (string, required): Name of the city

**Example Request:**
```
GET /api/weather?city=Delhi
```

**Success Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "city": {
      "id": 1,
      "name": "Delhi",
      "country": "India"
    },
    "weather": {
      "id": 1,
      "city_id": 1,
      "temperature": 28.5,
      "humidity": 65,
      "wind_speed": 12.3,
      "wind_direction": 180,
      "pressure": 1013.2,
      "visibility": 10.0,
      "weather_condition": "Haze",
      "timestamp": "2024-01-01T12:00:00"
    }
  },
  "source": "Database"
}
```

---

### Health Advice Endpoints

#### Get Health Advice
Get health recommendations based on AQI value.

**Endpoint:** `GET /api/health/advice`

**Query Parameters:**
- `aqi` (integer, optional): AQI value
- `category` (string, optional): AQI category name

**Example Request:**
```
GET /api/health/advice?aqi=156
```

**Success Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "category": "Unhealthy",
    "aqi_range": "151-200",
    "color": "#FF0000",
    "description": "Everyone may begin to experience health effects; members of sensitive groups may experience more serious health effects.",
    "recommendations": [
      "Everyone should reduce prolonged outdoor exertion",
      "Sensitive groups should avoid outdoor activities",
      "Wear N95 masks when going outside",
      "Keep windows closed and use air purifiers",
      "Stay hydrated"
    ],
    "sensitive_groups": [
      "People with respiratory conditions",
      "People with heart disease",
      "Children and teenagers",
      "Older adults",
      "People who are active outdoors"
    ]
  }
}
```

---

### Alerts Endpoints

#### Get Alerts
Get active pollution alerts for a city or all cities.

**Endpoint:** `GET /api/alerts`

**Query Parameters:**
- `city` (string, optional): Name of the city (if not provided, returns all alerts)

**Example Request:**
```
GET /api/alerts?city=Delhi
```

**Success Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "city": {
      "id": 1,
      "name": "Delhi",
      "country": "India"
    },
    "alerts": [
      {
        "id": 1,
        "city_id": 1,
        "alert_type": "High AQI",
        "severity": "High",
        "message": "Air quality is unhealthy. Reduce outdoor activities.",
        "aqi_threshold": 150,
        "pollutant": "PM2.5",
        "is_active": true,
        "created_at": "2024-01-01T12:00:00"
      }
    ],
    "count": 2
  }
}
```

---

## Error Responses

All endpoints may return the following error responses:

### 400 Bad Request
```json
{
  "success": false,
  "error": "Bad request"
}
```

### 404 Not Found
```json
{
  "success": false,
  "error": "Not found",
  "message": "The requested resource was not found"
}
```

### 500 Internal Server Error
```json
{
  "success": false,
  "error": "Internal server error",
  "message": "An unexpected error occurred"
}
```

---

## Rate Limiting
Currently, no rate limiting is implemented. In production, implement rate limiting to prevent abuse.

## CORS
The API supports CORS for the following origins:
- `http://localhost:3000`
- `http://127.0.0.1:3000`

Allowed methods: GET, POST, PUT, DELETE, OPTIONS
Allowed headers: Content-Type, Authorization

---

## Data Models

### City
```json
{
  "id": 1,
  "name": "Delhi",
  "country": "India",
  "latitude": 28.6139,
  "longitude": 77.2090,
  "population": 32941000,
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

### AQI History
```json
{
  "id": 1,
  "city_id": 1,
  "aqi_value": 156,
  "pm25": 85.3,
  "pm10": 120.5,
  "co": 2.1,
  "no2": 45.2,
  "so2": 12.8,
  "o3": 35.6,
  "aqi_category": "Unhealthy",
  "timestamp": "2024-01-01T12:00:00",
  "created_at": "2024-01-01T12:00:00"
}
```

### Weather
```json
{
  "id": 1,
  "city_id": 1,
  "temperature": 28.5,
  "humidity": 65,
  "wind_speed": 12.3,
  "wind_direction": 180,
  "pressure": 1013.2,
  "visibility": 10.0,
  "weather_condition": "Haze",
  "timestamp": "2024-01-01T12:00:00",
  "created_at": "2024-01-01T12:00:00"
}
```

### Prediction
```json
{
  "id": 1,
  "city_id": 1,
  "predicted_aqi": 148.5,
  "prediction_date": "2024-01-08",
  "model_used": "Random Forest",
  "model_version": "v1.0",
  "confidence_score": 0.85,
  "created_at": "2024-01-01T12:00:00"
}
```

### Alert
```json
{
  "id": 1,
  "city_id": 1,
  "alert_type": "High AQI",
  "severity": "High",
  "message": "Air quality is unhealthy. Reduce outdoor activities.",
  "aqi_threshold": 150,
  "pollutant": "PM2.5",
  "is_active": true,
  "created_at": "2024-01-01T12:00:00",
  "updated_at": "2024-01-01T12:00:00"
}
```
