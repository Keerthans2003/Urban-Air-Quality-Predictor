import requests
endpoints = ['/api/cities', '/api/aqi/current?city=Delhi', '/api/weather?city=Delhi', '/api/alerts?city=Delhi', '/health']
for e in endpoints:
    try:
        r = requests.get(f'http://127.0.0.1:5000{e}', timeout=5)
        print(f'{e}: {r.status_code}')
    except Exception as ex:
        print(f'{e}: ERROR - {type(ex).__name__}')
