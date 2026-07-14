import requests
import json

# Test fetching AQI data which should trigger backend to fetch from OpenWeather and save to DB
cities_to_test = ['New Delhi', 'Mumbai', 'Bengaluru']

for city in cities_to_test:
    try:
        r = requests.get(f'http://127.0.0.1:5000/api/aqi/current?city={city}', timeout=10)
        print(f'\n{city}: {r.status_code}')
        data = r.json()
        if data.get('success') and data.get('data'):
            aqi_data = data['data']
            print(f'  AQI: {aqi_data.get("aqi", "N/A")}')
            print(f'  PM2.5: {aqi_data.get("pm25", "N/A")} µg/m³')
            print(f'  Source: {aqi_data.get("source", "N/A")}')
        else:
            print(f'  Response: {str(data)[:200]}')
    except Exception as e:
        print(f'{city}: ERROR - {type(e).__name__}')
