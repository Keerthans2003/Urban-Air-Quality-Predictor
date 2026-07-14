import sys
import os
import json

# Ensure backend package is importable when running this script
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import create_app

# Import helper lazily after app context

def main(city_name):
    app = create_app()
    # Avoid starting scheduler here; we only need config and DB access
    try:
        from app import setup_app
        setup_app(app)
    except Exception:
        pass

    with app.app_context():
        from app.utils.helpers import fetch_current_aqi_from_api
        print(f"Forcing live API fetch for city: {city_name}\n")
        result = fetch_current_aqi_from_api(city_name)
        print(json.dumps(result, indent=2, default=str))


if __name__ == '__main__':
    city = sys.argv[1] if len(sys.argv) > 1 else 'Bengaluru'
    main(city)
