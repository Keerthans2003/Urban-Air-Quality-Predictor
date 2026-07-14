"""Seed the database with a list of major Indian cities and their coordinates.
Requires OPENWEATHER_API_KEY in environment to geocode coordinates.
Run: python backend/scripts/seed_cities.py
"""
import os
import sys
import json
from pathlib import Path

# Make backend package discoverable when running from repository root.
ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR))

from app import create_app
from app.utils.database import init_db, add_or_update_city

SAMPLE_CITIES = [
    'New Delhi', 'Mumbai', 'Kolkata', 'Chennai', 'Bengaluru', 'Hyderabad', 'Pune', 'Ahmedabad', 'Lucknow', 'Jaipur'
]


def main():
    os.environ.setdefault('FLASK_ENV', 'development')
    app = create_app()
    init_db(app)

    with app.app_context():
        for name in SAMPLE_CITIES:
            try:
                add_or_update_city(name)
                print(f'Seeded/updated city: {name}')
            except Exception as e:
                print(f'Failed to seed {name}: {e}')


if __name__ == '__main__':
    main()
