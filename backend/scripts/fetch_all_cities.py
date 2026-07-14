import requests
import time

BACKEND = 'http://127.0.0.1:5000'

def get_cities():
    try:
        r = requests.get(f'{BACKEND}/api/cities', timeout=10)
        r.raise_for_status()
        data = r.json()
        if data.get('success') and data.get('data'):
            return [c.get('name') for c in data['data']]
    except Exception as e:
        print('Failed to fetch cities list:', e)
    return []


def fetch_city_live(city):
    try:
        r = requests.get(f'{BACKEND}/api/aqi/current', params={'city': city}, timeout=15)
        print(f"{city}: AQI fetch ->", r.status_code)
        time.sleep(0.2)
    except Exception as e:
        print(f"{city}: ERROR ->", e)


if __name__ == '__main__':
    cities = get_cities()
    if not cities:
        print('No cities found. Ensure backend is running and /api/cities is available.')
    else:
        print(f'Found {len(cities)} cities. Fetching live AQI for each...')
        for city in cities:
            fetch_city_live(city)
        print('Done.')
