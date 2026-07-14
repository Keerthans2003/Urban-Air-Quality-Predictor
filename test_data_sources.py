"""
Comprehensive test script for data source redesign
Tests weather, AQI, and data source tracking with 6 Indian cities
"""

import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:5000/api"

# Test cities
TEST_CITIES = [
    "Bengaluru",
    "Delhi",
    "Mumbai",
    "Hyderabad",
    "Chennai",
    "Pune"
]

def test_weather(city):
    """Test weather endpoint"""
    print(f"\n{'='*60}")
    print(f"Testing Weather for {city}")
    print('='*60)
    
    try:
        response = requests.get(f"{BASE_URL}/weather", params={"city": city}, timeout=15)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Status: {response.status_code}")
            print(f"   Source: {data.get('source', 'Unknown')}")
            print(f"   Units: {data.get('units', {})}")
            
            if data.get('data'):
                weather = data['data']
                print(f"   Temperature: {weather.get('temperature')}°C")
                print(f"   Feels Like: {weather.get('feels_like')}°C")
                print(f"   Humidity: {weather.get('humidity')}%")
                print(f"   Pressure: {weather.get('pressure')} hPa")
                print(f"   Wind Speed: {weather.get('wind_speed')} km/h")
                print(f"   Visibility: {weather.get('visibility')} km")
                print(f"   Cloud Coverage: {weather.get('cloud_coverage')}%")
                print(f"   Weather: {weather.get('weather_condition')}")
                print(f"   Sunrise: {weather.get('sunrise')}")
                print(f"   Sunset: {weather.get('sunset')}")
            return True
        else:
            print(f"❌ Status: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def test_aqi(city):
    """Test AQI endpoint"""
    print(f"\n{'='*60}")
    print(f"Testing AQI for {city}")
    print('='*60)
    
    try:
        response = requests.get(f"{BASE_URL}/aqi/current", params={"city": city}, timeout=15)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Status: {response.status_code}")
            print(f"   AQI Source: {data.get('aqi_source', 'Unknown')}")
            print(f"   Pollutant Source: {data.get('pollutant_source', 'Unknown')}")
            print(f"   AQI Type: {data.get('aqi_type', 'Unknown')}")
            print(f"   Last Updated: {data.get('last_updated', 'Unknown')}")
            
            if data.get('data'):
                aqi = data['data']
                print(f"   AQI Value: {aqi.get('aqi')}")
                print(f"   Category: {aqi.get('aqi_category')}")
                print(f"   PM2.5: {aqi.get('pm25')}")
                print(f"   PM10: {aqi.get('pm10')}")
                print(f"   NO2: {aqi.get('no2')}")
                print(f"   SO2: {aqi.get('so2')}")
                print(f"   O3: {aqi.get('o3')}")
                print(f"   CO: {aqi.get('co')}")
            return True
        else:
            print(f"❌ Status: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def test_all_cities():
    """Test all cities"""
    print(f"\n{'#'*60}")
    print(f"# DATA SOURCE REDESIGN TEST REPORT")
    print(f"# Testing 6 Indian Cities")
    print(f"# Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"#{'#'*58}")
    
    results = {
        'weather': {},
        'aqi': {}
    }
    
    for city in TEST_CITIES:
        results['weather'][city] = test_weather(city)
        results['aqi'][city] = test_aqi(city)
    
    # Summary
    print(f"\n{'='*60}")
    print("SUMMARY")
    print('='*60)
    
    weather_passed = sum(1 for v in results['weather'].values() if v)
    aqi_passed = sum(1 for v in results['aqi'].values() if v)
    
    print(f"Weather Tests: {weather_passed}/{len(TEST_CITIES)} passed")
    print(f"AQI Tests: {aqi_passed}/{len(TEST_CITIES)} passed")
    print(f"Overall: {weather_passed + aqi_passed}/{len(TEST_CITIES) * 2} tests passed")
    
    return results

if __name__ == '__main__':
    print("Starting comprehensive data source redesign tests...")
    test_all_cities()
