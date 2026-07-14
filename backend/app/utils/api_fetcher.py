"""
API Fetcher Module
Fetches real-time data from multiple sources:
- OpenWeather Current Weather API (weather data)
- OpenWeather Air Pollution API (pollutant concentrations)
- WAQI API (actual AQI values)
"""

import requests
import logging
from datetime import datetime
from flask import current_app

logger = logging.getLogger(__name__)


class APIDataFetcher:
    """Fetches weather, pollution, and AQI data from various APIs"""
    
    def __init__(self):
        self.openweather_base_url = "https://api.openweathermap.org/data/2.5"
        self.openweather_geo_url = "https://api.openweathermap.org/geo/1.0"
        self.waqi_base_url = "https://api.waqi.info"
        self.openaq_base_url = "https://api.openaq.org/v2"
        self.openweather_api_key = current_app.config.get('OPENWEATHER_API_KEY', '') if current_app else ''
        self.waqi_api_key = current_app.config.get('WAQI_API_KEY', '') if current_app else ''
    
    # ==================== WEATHER DATA ====================
    
    def get_coordinates(self, city_name, country=None):
        """
        Get city coordinates using OpenWeather Geocoding API
        
        Args:
            city_name: Name of the city
            country: Optional country code (ISO 3166)
            
        Returns:
            Tuple of (latitude, longitude) or None if failed
        """
        try:
            if not self.openweather_api_key:
                logger.warning("OpenWeather API key not configured")
                return None
            
            query = f"{city_name},{country}" if country else city_name
            url = f"{self.openweather_geo_url}/direct"
            params = {
                'q': query,
                'limit': 1,
                'appid': self.openweather_api_key
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200 and response.json():
                data = response.json()[0]
                return (data.get('lat'), data.get('lon'))
            else:
                logger.warning(f"Could not find coordinates for {city_name}")
                return None
                
        except Exception as e:
            logger.error(f"Error getting coordinates: {e}")
            return None
    
    def fetch_weather(self, city_name, latitude=None, longitude=None):
        """
        Fetch current weather data from OpenWeather Current Weather API
        
        Args:
            city_name: Name of the city
            latitude: Optional latitude
            longitude: Optional longitude
            
        Returns:
            Dictionary with weather data or None if failed
        """
        try:
            if not self.openweather_api_key:
                logger.warning("OpenWeather API key not configured")
                return None
            
            # Get coordinates if not provided
            if not latitude or not longitude:
                coords = self.get_coordinates(city_name)
                if not coords:
                    logger.error(f"Could not get coordinates for {city_name}")
                    return None
                latitude, longitude = coords
            
            url = f"{self.openweather_base_url}/weather"
            params = {
                'lat': latitude,
                'lon': longitude,
                'units': 'metric',
                'appid': self.openweather_api_key
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                return self._parse_weather_response(data)
            else:
                logger.error(f"OpenWeather API error: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"Error fetching weather data: {e}")
            return None
    
    def _parse_weather_response(self, data):
        """Parse OpenWeather weather response"""
        try:
            main = data.get('main', {})
            wind = data.get('wind', {})
            clouds = data.get('clouds', {})
            sys = data.get('sys', {})
            weather = data.get('weather', [{}])[0]
            
            # Convert wind speed from m/s to km/h
            wind_speed_ms = wind.get('speed', 0)
            wind_speed_kmh = wind_speed_ms * 3.6
            
            # Convert visibility from meters to kilometers
            visibility_m = data.get('visibility', 0)
            visibility_km = visibility_m / 1000
            
            return {
                'temperature': main.get('temp'),
                'feels_like': main.get('feels_like'),
                'humidity': main.get('humidity'),
                'pressure': main.get('pressure'),
                'wind_speed': round(wind_speed_kmh, 1),  # km/h
                'wind_direction': wind.get('deg'),
                'visibility': round(visibility_km, 2),  # km
                'cloud_coverage': clouds.get('all'),
                'weather_description': weather.get('description'),
                'weather_main': weather.get('main'),
                'weather_icon': weather.get('icon'),
                'sunrise': sys.get('sunrise'),
                'sunset': sys.get('sunset'),
                'timestamp': datetime.fromtimestamp(data.get('dt')).isoformat(),
                'source': 'OpenWeather Current API',
                'success': True
            }
        except Exception as e:
            logger.error(f"Error parsing weather response: {e}")
            return None
    
    # ==================== POLLUTANT DATA ====================
    
    def fetch_pollutants(self, latitude, longitude):
        """
        Fetch pollutant concentrations from OpenWeather Air Pollution API
        
        Args:
            latitude: Latitude
            longitude: Longitude
            
        Returns:
            Dictionary with pollutant data or None if failed
        """
        try:
            if not self.openweather_api_key:
                logger.warning("OpenWeather API key not configured")
                return None
            
            url = f"{self.openweather_base_url}/air_pollution"
            params = {
                'lat': latitude,
                'lon': longitude,
                'appid': self.openweather_api_key
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('list'):
                    return self._parse_pollutants_response(data['list'][0])
            else:
                logger.error(f"OpenWeather Air Pollution API error: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"Error fetching pollutant data: {e}")
            return None
    
    def _parse_pollutants_response(self, data):
        """Parse OpenWeather air pollution response"""
        try:
            components = data.get('components', {})
            logger.debug(f"Raw pollutant components from OpenWeather: {components}")
            
            # Convert units: OpenWeather returns in µg/m³ for most pollutants
            # CO needs conversion from µg/m³ to mg/m³ for CPCB AQI calculation
            pollutants = {}
            
            # PM2.5 - µg/m³ (no conversion needed)
            if components.get('pm2_5') is not None:
                pollutants['pm25'] = round(float(components.get('pm2_5')), 2)
            
            # PM10 - µg/m³ (no conversion needed)
            if components.get('pm10') is not None:
                pollutants['pm10'] = round(float(components.get('pm10')), 2)
            
            # NO2 - µg/m³ (no conversion needed)
            if components.get('no2') is not None:
                pollutants['no2'] = round(float(components.get('no2')), 2)
            
            # SO2 - µg/m³ (no conversion needed)
            if components.get('so2') is not None:
                pollutants['so2'] = round(float(components.get('so2')), 2)
            
            # CO - Convert from µg/m³ to mg/m³ (divide by 1000) for CPCB standards
            if components.get('co') is not None:
                co_ug_m3 = float(components.get('co'))
                co_mg_m3 = co_ug_m3 / 1000  # Convert µg/m³ to mg/m³
                pollutants['co'] = round(co_mg_m3, 3)  # More precision for CO
                logger.debug(f"CO conversion: {co_ug_m3} µg/m³ -> {co_mg_m3} mg/m³")
            
            # O3 - µg/m³ (no conversion needed)
            if components.get('o3') is not None:
                pollutants['o3'] = round(float(components.get('o3')), 2)
            
            logger.info(f"Parsed pollutants with correct units: {pollutants}")
            
            return {
                'pollutants': pollutants,
                'timestamp': datetime.fromtimestamp(data.get('dt')).isoformat(),
                'source': 'OpenWeather Air Pollution API',
                'success': True
            }
        except Exception as e:
            logger.error(f"Error parsing pollutants response: {e}")
            return None
    
    # ==================== AQI DATA ====================
    
    def fetch_aqi(self, city_name, latitude=None, longitude=None):
        """
        Fetch actual AQI value from multiple sources (mugilu, WAQI)
        
        Args:
            city_name: Name of the city
            latitude: Optional latitude
            longitude: Optional longitude
            
        Returns:
            Dictionary with AQI data or None if failed
        """
        try:
            # Try mugilu.live first (free, no token, CPCB data for India)
            aqi_data = self._fetch_mugilu_aqi(city_name)
            if aqi_data:
                return aqi_data
            
            # Try WAQI by city name
            aqi_data = self._fetch_waqi_aqi(city_name)
            if aqi_data:
                return aqi_data
            
            # Try WAQI with coordinates if available
            if latitude and longitude:
                logger.info(f"Trying WAQI with coordinates for {city_name}")
                aqi_data = self._fetch_waqi_by_coordinates(latitude, longitude)
                if aqi_data:
                    return aqi_data
            
            logger.warning(f"No live AQI data available for {city_name}")
            return None
                
        except Exception as e:
            logger.error(f"Error fetching AQI data: {e}")
            return None
    
    def _fetch_mugilu_aqi(self, city_name):
        """
        Fetch AQI from mugilu.live API (free, no token, CPCB data for India)
        
        Args:
            city_name: Name of the city
            
        Returns:
            Dictionary with AQI data or None if failed
        """
        try:
            # Normalize city name for mugilu API
            city_slug = city_name.lower().replace(' ', '').replace('-', '')
            
            # Comprehensive city name variations for better matching
            city_variations = [city_slug]
            
            # Major city variations
            city_mapping = {
                'bengaluru': ['bangalore'],
                'bangalore': ['bengaluru'],
                'mumbai': ['bombay'],
                'chennai': ['madras'],
                'kolkata': ['calcutta'],
                'newdelhi': ['delhi', 'newdelhi'],
                'delhi': ['newdelhi', 'delhi'],
                'pune': ['poona'],
                'varanasi': ['benares'],
                'kochi': ['cochin'],
                'thiruvananthapuram': ['trivandrum'],
                'guwahati': ['gauhati'],
                'vijayawada': ['bezawada'],
                'visakhapatnam': ['vizag', 'visakha'],
                'hubli': ['hubballi'],
                'mysore': ['mysuru'],
                'mangalore': ['mangaluru'],
                'belgaum': ['belagavi'],
                'gulbarga': ['kalaburagi'],
                'shimla': ['simla'],
                'dehradun': ['dehradoon'],
                'raipur': ['raipur'],
                'ranchi': ['ranchi'],
                'jamshedpur': ['tatanagar'],
                'dhanbad': ['dhanbad'],
                'bokaro': ['bokaro'],
                'asansol': ['asansol'],
                'siliguri': ['siliguri'],
                'durgapur': ['durgapur'],
                'nagpur': ['nagpur'],
                'nasik': ['nashik'],
                'aurangabad': ['aurangabad'],
                'solapur': ['sholapur'],
                'kolhapur': ['kolhapur'],
                'amravati': ['amravati'],
                'nanded': ['nanded'],
                'latur': ['latur'],
                'akola': ['akola'],
                'jalgaon': ['jalgaon'],
                'bhusawal': ['bhusawal'],
                'dhule': ['dhule'],
                'nandurbar': ['nandurbar'],
                'chandrapur': ['chandrapur'],
                'gondia': ['gondia'],
                'bhandara': ['bhandara'],
                'wardha': ['wardha'],
                'yavatmal': ['yavatmal'],
                'washim': ['washim'],
                'buldhana': ['buldhana'],
                'akola': ['akola'],
                'amravati': ['amravati'],
                'nagpur': ['nagpur'],
                'gadchiroli': ['gadchiroli'],
                'chandrapur': ['chandrapur'],
                'yavatmal': ['yavatmal'],
                'washim': ['washim'],
                'hingoli': ['hingoli'],
                'nanded': ['nanded'],
                'parbhani': ['parbhani'],
                'latur': ['latur'],
                'osmanabad': ['osmanabad'],
                'solapur': ['solapur'],
                'sangli': ['sangli'],
                'kolhapur': ['kolhapur'],
                'satara': ['satara'],
                'ratnagiri': ['ratnagiri'],
                'sindhudurg': ['sindhudurg'],
                'mumbai': ['mumbai', 'bombay'],
                'thane': ['thane'],
                'pune': ['pune', 'poona'],
                'nashik': ['nashik', 'nasik'],
                'aurangabad': ['aurangabad'],
                'nagpur': ['nagpur'],
                'solapur': ['solapur'],
                'kolhapur': ['kolhapur'],
                'mira-bhayandar': ['mirabhayandar', 'mirabhayandar'],
                'navimumbai': ['navimumbai', 'navimumbai'],
                'vasai-virar': ['vasaivirar', 'vasaivirar'],
                'bhiwandi': ['bhiwandi'],
                'kalyan-dombivli': ['kalyandombivli', 'kalyandombivli'],
                'amravati': ['amravati'],
                'nanded-waghala': ['nandedwaghala', 'nandedwaghala'],
                'sangli-mirajkupwad': ['sanglimirajkupwad', 'sanglimirajkupwad'],
                'malegaon': ['malegaon'],
                'akola': ['akola'],
                'latur': ['latur'],
                'nandurbar': ['nandurbar'],
                'dhule': ['dhule'],
                'jalgaon': ['jalgaon'],
                'ahmednagar': ['ahmednagar'],
                'solapur': ['solapur'],
                'satara': ['satara'],
                'amravati': ['amravati'],
                'nanded': ['nanded'],
                'wardha': ['wardha'],
                'yavatmal': ['yavatmal'],
                'aurangabad': ['aurangabad'],
                'nanded': ['nanded'],
                'latur': ['latur'],
                'nashik': ['nashik'],
                'jalgaon': ['jalgaon'],
                'dhule': ['dhule'],
                'akola': ['akola'],
                'amravati': ['amravati'],
                'nanded': ['nanded'],
                'latur': ['latur'],
                'osmanabad': ['osmanabad'],
                'solapur': ['solapur'],
                'kolhapur': ['kolhapur'],
                'sangli': ['sangli'],
                'satara': ['satara'],
                'ratnagiri': ['ratnagiri'],
                'sindhudurg': ['sindhudurg'],
                'mumbai': ['mumbai'],
                'thane': ['thane'],
                'navimumbai': ['navimumbai'],
                'vasai-virar': ['vasai-virar'],
                'bhiwandi': ['bhiwandi'],
                'kalyan-dombivli': ['kalyan-dombivli'],
                'amravati': ['amravati'],
                'nanded-waghala': ['nanded-waghala'],
                'sangli-mirajkupwad': ['sangli-mirajkupwad'],
                'malegaon': ['malegaon'],
                'akola': ['akola'],
                'latur': ['latur'],
                'nandurbar': ['nandurbar'],
                'dhule': ['dhule'],
                'jalgaon': ['jalgaon'],
                'ahmednagar': ['ahmednagar'],
                'solapur': ['solapur'],
                'satara': ['satara'],
                'amravati': ['amravati'],
                'nanded': ['nanded'],
                'wardha': ['wardha'],
                'yavatmal': ['yavatmal'],
                'aurangabad': ['aurangabad'],
                'nanded': ['nanded'],
                'latur': ['latur'],
                'nashik': ['nashik'],
                'jalgaon': ['jalgaon'],
                'dhule': ['dhule'],
                'akola': ['akola'],
                'amravati': ['amravati'],
                'nanded': ['nanded'],
                'latur': ['latur'],
                'osmanabad': ['osmanabad'],
                'solapur': ['solapur'],
                'kolhapur': ['kolhapur'],
                'sangli': ['sangli'],
                'satara': ['satara'],
                'ratnagiri': ['ratnagiri'],
                'sindhudurg': ['sindhudurg'],
                'goa': ['goa', 'panaji'],
                'panaji': ['panaji', 'goa'],
                'vascodagama': ['vascodagama', 'vasco'],
                'margao': ['margao'],
                'mapusa': ['mapusa'],
                'ponda': ['ponda'],
                'bicholim': ['bicholim'],
                'curchorem': ['curchorem'],
                'sanquelim': ['sanquelim'],
                'quepem': ['quepem'],
                'canacona': ['canacona'],
                'sanguem': ['sanguem'],
                'dharbandora': ['dharbandora'],
                'salcete': ['salcete'],
                'tiswadi': ['tiswadi'],
                'bardez': ['bardez'],
                'pedne': ['pedne'],
                'pernem': ['pernem'],
                'bicholim': ['bicholim'],
                'sattari': ['sattari'],
                'ponda': ['ponda'],
                'quepem': ['quepem'],
                'canacona': ['canacona'],
                'sanguem': ['sanguem'],
                'dharbandora': ['dharbandora'],
                'salcete': ['salcete'],
                'tiswadi': ['tiswadi'],
                'bardez': ['bardez'],
                'pedne': ['pedne'],
                'pernem': ['pernem'],
                'bicholim': ['bicholim'],
                'sattari': ['sattari'],
            }
            
            # Add variations if city is in mapping
            if city_slug in city_mapping:
                city_variations.extend(city_mapping[city_slug])
            
            # Remove duplicates while preserving order
            city_variations = list(dict.fromkeys(city_variations))
            
            for city_variant in city_variations:
                url = f"https://mugilu.live/c/{city_variant}.json"
                
                logger.info(f"Requesting mugilu.live data for: {city_variant}")
                response = requests.get(url, timeout=10)
                logger.info(f"mugilu.live response status: {response.status_code}")
                
                if response.status_code == 200:
                    data = response.json()
                    logger.debug(f"mugilu.live response: {data}")
                    
                    if data.get('air') and data['air'].get('aqi'):
                        logger.info(f"Successfully fetched mugilu.live data for {city_name} using variant: {city_variant}")
                        return self._parse_mugilu_response(data)
            
            logger.warning(f"No mugilu.live data found for {city_name} after trying {len(city_variations)} variations")
            return None
                
        except Exception as e:
            logger.error(f"Error fetching mugilu.live data for {city_name}: {e}")
            return None
    
    def _parse_mugilu_response(self, data):
        """Parse mugilu.live API response"""
        try:
            air_data = data.get('air', {})
            aqi = air_data.get('aqi')
            
            if aqi is None:
                logger.warning("No AQI value in mugilu.live response")
                return None
            
            logger.info(f"mugilu.live AQI: {aqi}")
            
            # Extract pollutants
            pollutants = {}
            pollutants_data = air_data.get('pollutants', {})
            
            if 'pm25' in pollutants_data:
                pollutants['pm25'] = round(float(pollutants_data['pm25']), 2)
                logger.debug(f"mugilu.live PM2.5: {pollutants['pm25']} µg/m³")
            
            if 'pm10' in pollutants_data:
                pollutants['pm10'] = round(float(pollutants_data['pm10']), 2)
                logger.debug(f"mugilu.live PM10: {pollutants['pm10']} µg/m³")
            
            if 'no2' in pollutants_data:
                pollutants['no2'] = round(float(pollutants_data['no2']), 2)
                logger.debug(f"mugilu.live NO2: {pollutants['no2']} µg/m³")
            
            if 'so2' in pollutants_data:
                pollutants['so2'] = round(float(pollutants_data['so2']), 2)
                logger.debug(f"mugilu.live SO2: {pollutants['so2']} µg/m³")
            
            if 'o3' in pollutants_data:
                pollutants['o3'] = round(float(pollutants_data['o3']), 2)
                logger.debug(f"mugilu.live O3: {pollutants['o3']} µg/m³")
            
            if 'co' in pollutants_data:
                pollutants['co'] = round(float(pollutants_data['co']), 3)
                logger.debug(f"mugilu.live CO: {pollutants['co']} mg/m³")
            
            # Get station info
            station = air_data.get('station', {})
            station_name = station.get('name', 'Unknown')
            source = air_data.get('source', 'mugilu.live')
            
            # Extract wind data from mugilu.live (more accurate)
            wind_data = data.get('wind', {})
            wind_speed = wind_data.get('speed_kmh')
            wind_gust = wind_data.get('gust_kmh')
            wind_direction = wind_data.get('direction_deg')
            
            # Extract temperature data
            heat_data = data.get('heat', {})
            temperature = heat_data.get('temp_c')
            humidity = heat_data.get('humidity_pct')
            
            logger.info(f"Successfully parsed mugilu.live data - AQI: {aqi}, Station: {station_name}, Source: {source}")
            
            return {
                'aqi_value': int(aqi),
                'pollutants': pollutants,
                'timestamp': data.get('as_of', datetime.now().isoformat()),
                'source': f"mugilu.live ({source}) - CPCB Monitoring",
                'station': station_name,
                'wind_speed': wind_speed,
                'wind_gust': wind_gust,
                'wind_direction': wind_direction,
                'temperature': temperature,
                'humidity': humidity,
                'success': True
            }
                
        except Exception as e:
            logger.error(f"Error parsing mugilu.live response: {e}")
            return None
    
    def _fetch_waqi_aqi(self, city_name):
        """
        Fetch AQI from WAQI (World Air Quality Index) API with comprehensive city name variations
        
        Args:
            city_name: Name of the city
            
        Returns:
            Dictionary with AQI data or None if failed
        """
        try:
            # Try different city name variations for better matching
            city_variations = [city_name]
            
            # Comprehensive city name variations for WAQI matching
            city_lower = city_name.lower()
            city_mapping = {
                'bengaluru': ['Bangalore', 'bangalore', 'Bengaluru'],
                'bangalore': ['Bengaluru', 'bengaluru', 'Bangalore'],
                'mumbai': ['Bombay', 'bombay', 'Mumbai'],
                'chennai': ['Madras', 'madras', 'Chennai'],
                'kolkata': ['Calcutta', 'calcutta', 'Kolkata'],
                'new delhi': ['Delhi', 'delhi', 'New Delhi', 'Delhi, India'],
                'delhi': ['New Delhi', 'new delhi', 'Delhi', 'Delhi, India'],
                'pune': ['Poona', 'poona', 'Pune'],
                'varanasi': ['Benares', 'benares', 'Varanasi'],
                'kochi': ['Cochin', 'cochin', 'Kochi'],
                'thiruvananthapuram': ['Trivandrum', 'trivandrum', 'Thiruvananthapuram'],
                'guwahati': ['Gauhati', 'gauhati', 'Guwahati'],
                'vijayawada': ['Bezawada', 'bezawada', 'Vijayawada'],
                'visakhapatnam': ['Vizag', 'vizag', 'Visakha', 'visakha', 'Visakhapatnam'],
                'hubli': ['Hubballi', 'hubballi', 'Hubli'],
                'mysore': ['Mysuru', 'mysuru', 'Mysore'],
                'mangalore': ['Mangaluru', 'mangaluru', 'Mangalore'],
                'belgaum': ['Belagavi', 'belagavi', 'Belgaum'],
                'gulbarga': ['Kalaburagi', 'kalaburagi', 'Gulbarga'],
                'shimla': ['Simla', 'simla', 'Shimla'],
                'dehradun': ['Dehradoon', 'dehradoon', 'Dehradun'],
                'raipur': ['Raipur'],
                'ranchi': ['Ranchi'],
                'jamshedpur': ['Tatanagar', 'tatanagar', 'Jamshedpur'],
                'dhanbad': ['Dhanbad'],
                'bokaro': ['Bokaro'],
                'asansol': ['Asansol'],
                'siliguri': ['Siliguri'],
                'durgapur': ['Durgapur'],
                'nagpur': ['Nagpur'],
                'nasik': ['Nashik', 'nashik', 'Nasik'],
                'aurangabad': ['Aurangabad'],
                'solapur': ['Sholapur', 'sholapur', 'Solapur'],
                'kolhapur': ['Kolhapur'],
                'amravati': ['Amravati'],
                'nanded': ['Nanded'],
                'latur': ['Latur'],
                'akola': ['Akola'],
                'jalgaon': ['Jalgaon'],
                'bhusawal': ['Bhusawal'],
                'dhule': ['Dhule'],
                'nandurbar': ['Nandurbar'],
                'chandrapur': ['Chandrapur'],
                'gondia': ['Gondia'],
                'bhandara': ['Bhandara'],
                'wardha': ['Wardha'],
                'yavatmal': ['Yavatmal'],
                'washim': ['Washim'],
                'buldhana': ['Buldhana'],
                'gadchiroli': ['Gadchiroli'],
                'hingoli': ['Hingoli'],
                'parbhani': ['Parbhani'],
                'osmanabad': ['Osmanabad'],
                'sangli': ['Sangli'],
                'satara': ['Satara'],
                'ratnagiri': ['Ratnagiri'],
                'sindhudurg': ['Sindhudurg'],
                'thane': ['Thane'],
                'navimumbai': ['Navi Mumbai', 'navimumbai'],
                'vasai-virar': ['Vasai-Virar', 'vasaivirar'],
                'bhiwandi': ['Bhiwandi'],
                'kalyan-dombivli': ['Kalyan-Dombivli', 'kalyandombivli'],
                'malegaon': ['Malegaon'],
                'ahmednagar': ['Ahmednagar'],
                'panaji': ['Panaji', 'Panjim'],
                'vascodagama': ['Vasco da Gama', 'Vasco'],
                'margao': ['Margao'],
                'mapusa': ['Mapusa'],
                'ponda': ['Ponda'],
                'bicholim': ['Bicholim'],
                'curchorem': ['Curchorem'],
                'sanquelim': ['Sanquelim'],
                'quepem': ['Quepem'],
                'canacona': ['Canacona'],
                'sanguem': ['Sanguem'],
                'dharbandora': ['Dharbandora'],
                'salcete': ['Salcete'],
                'tiswadi': ['Tiswadi'],
                'bardez': ['Bardez'],
                'pedne': ['Pedne'],
                'pernem': ['Pernem'],
                'sattari': ['Sattari'],
            }
            
            # Add variations if city is in mapping
            if city_lower in city_mapping:
                city_variations.extend(city_mapping[city_lower])
            
            # Remove duplicates while preserving order
            city_variations = list(dict.fromkeys(city_variations))
            
            for city_variant in city_variations:
                result = self._try_waqi_search(city_variant)
                if result:
                    logger.info(f"WAQI data found for {city_name} using variant: {city_variant}")
                    return result
            
            logger.warning(f"No WAQI data found for {city_name} after trying {len(city_variations)} variations")
            return None
                
        except Exception as e:
            logger.error(f"Error fetching WAQI AQI data for {city_name}: {e}")
            return None
    
    def _try_waqi_search(self, city_name):
        """Try WAQI search for a specific city name"""
        try:
            url = f"{self.waqi_base_url}/search"
            params = {
                'keyword': city_name
            }
            
            # Add token if available
            if self.waqi_api_key:
                params['token'] = self.waqi_api_key
            
            logger.debug(f"Trying WAQI search for: {city_name}")
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get('status') == 'ok' and len(data.get('data', [])) > 0:
                    station_data = data['data'][0]
                    station_url = station_data.get('uid')
                    station_name = station_data.get('station', {}).get('name', 'Unknown')
                    logger.debug(f"Found WAQI station: {station_name} ({station_url})")
                    
                    if station_url:
                        return self._fetch_waqi_station_data(station_url)
            
            return None
                
        except Exception as e:
            logger.debug(f"WAQI search failed for {city_name}: {e}")
            return None
    
    def _fetch_waqi_station_data(self, station_uid):
        """Fetch detailed station data from WAQI"""
        try:
            url = f"{self.waqi_base_url}/feed/@{station_uid}/"
            params = {}
            
            # Add token if available
            if self.waqi_api_key:
                params['token'] = self.waqi_api_key
            
            logger.info(f"Requesting WAQI station data for UID: {station_uid}")
            response = requests.get(url, params=params, timeout=10)
            logger.info(f"WAQI station response status: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                logger.debug(f"WAQI station response: {data}")
                
                if data.get('status') == 'ok':
                    result = self._parse_waqi_response(data['data'])
                    if result:
                        logger.info(f"Successfully parsed WAQI data for station {station_uid}")
                    return result
            
            logger.warning(f"WAQI station data not available for UID: {station_uid}")
            return None
                
        except Exception as e:
            logger.error(f"Error fetching WAQI station data for UID {station_uid}: {e}")
            return None
    
    def _fetch_waqi_by_coordinates(self, latitude, longitude):
        """Fetch WAQI data using coordinates (geographical location)"""
        try:
            url = f"{self.waqi_base_url}/feed/geo:{latitude};{longitude}/"
            params = {}
            
            # Add token if available
            if self.waqi_api_key:
                params['token'] = self.waqi_api_key
            
            logger.info(f"Requesting WAQI data for coordinates: {latitude}, {longitude}")
            response = requests.get(url, params=params, timeout=10)
            logger.info(f"WAQI geo response status: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                logger.debug(f"WAQI geo response: {data}")
                
                if data.get('status') == 'ok':
                    result = self._parse_waqi_response(data['data'])
                    if result:
                        logger.info(f"Successfully parsed WAQI data for coordinates {latitude}, {longitude}")
                    return result
            
            logger.warning(f"WAQI data not available for coordinates: {latitude}, {longitude}")
            return None
                
        except Exception as e:
            logger.error(f"Error fetching WAQI data for coordinates {latitude}, {longitude}: {e}")
            return None
    
    def _parse_waqi_response(self, data):
        """Parse WAQI API response"""
        try:
            iaqi = data.get('iaqi', {})
            aqi = data.get('aqi')
            
            if aqi is None:
                logger.warning("No AQI value in WAQI response")
                return None
            
            logger.info(f"WAQI response received - AQI: {aqi}")
            
            # Extract pollutants from WAQI response
            pollutants = {}
            
            # PM2.5 - µg/m³ (WAQI returns in µg/m³)
            if 'pm25' in iaqi and iaqi['pm25'].get('v') is not None:
                pollutants['pm25'] = round(float(iaqi['pm25']['v']), 2)
                logger.debug(f"WAQI PM2.5: {pollutants['pm25']} µg/m³")
            
            # PM10 - µg/m³
            if 'pm10' in iaqi and iaqi['pm10'].get('v') is not None:
                pollutants['pm10'] = round(float(iaqi['pm10']['v']), 2)
                logger.debug(f"WAQI PM10: {pollutants['pm10']} µg/m³")
            
            # NO2 - µg/m³
            if 'no2' in iaqi and iaqi['no2'].get('v') is not None:
                pollutants['no2'] = round(float(iaqi['no2']['v']), 2)
                logger.debug(f"WAQI NO2: {pollutants['no2']} µg/m³")
            
            # SO2 - µg/m³
            if 'so2' in iaqi and iaqi['so2'].get('v') is not None:
                pollutants['so2'] = round(float(iaqi['so2']['v']), 2)
                logger.debug(f"WAQI SO2: {pollutants['so2']} µg/m³")
            
            # CO - WAQI returns in µg/m³, convert to mg/m³ for CPCB standards
            if 'co' in iaqi and iaqi['co'].get('v') is not None:
                co_ug_m3 = float(iaqi['co']['v'])
                co_mg_m3 = co_ug_m3 / 1000  # Convert µg/m³ to mg/m³
                pollutants['co'] = round(co_mg_m3, 3)
                logger.debug(f"WAQI CO conversion: {co_ug_m3} µg/m³ -> {co_mg_m3} mg/m³")
            
            # O3 - µg/m³
            if 'o3' in iaqi and iaqi['o3'].get('v') is not None:
                pollutants['o3'] = round(float(iaqi['o3']['v']), 2)
                logger.debug(f"WAQI O3: {pollutants['o3']} µg/m³")
            
            time_data = data.get('time', {})
            iso_time = time_data.get('iso', datetime.now().isoformat()) if isinstance(time_data, dict) else datetime.now().isoformat()
            
            logger.info(f"Successfully parsed WAQI data - AQI: {aqi}, Pollutants: {pollutants}")
            
            return {
                'aqi_value': int(aqi),
                'pollutants': pollutants,
                'timestamp': iso_time,
                'source': 'WAQI (World Air Quality Index)',
                'success': True
            }
        except Exception as e:
            logger.error(f"Error parsing WAQI response: {e}")
            return None
    
    # ==================== COMBINED DATA FETCH ====================
    
    def fetch_all_data(self, city_name, latitude=None, longitude=None):
        """
        Fetch all data (weather, pollutants, AQI) for a city
        
        Args:
            city_name: Name of the city
            latitude: Optional latitude
            longitude: Optional longitude
            
        Returns:
            Dictionary with all data or None if all fail
        """
        try:
            # Get coordinates if not provided
            if not latitude or not longitude:
                coords = self.get_coordinates(city_name)
                if not coords:
                    logger.error(f"Could not get coordinates for {city_name}")
                    return None
                latitude, longitude = coords
            
            # Fetch weather data
            logger.info(f"Fetching weather for {city_name}")
            weather_data = self.fetch_weather(city_name, latitude, longitude)
            
            # Fetch pollutant data
            logger.info(f"Fetching pollutants for {city_name}")
            pollutants_data = self.fetch_pollutants(latitude, longitude)
            
            # Fetch AQI data
            logger.info(f"Fetching AQI for {city_name}")
            aqi_data = self.fetch_aqi(city_name, latitude, longitude)
            
            if weather_data:
                result = {
                    'weather': weather_data,
                    'pollutants': pollutants_data,
                    'aqi': aqi_data,
                    'city': city_name,
                    'latitude': latitude,
                    'longitude': longitude,
                    'timestamp': datetime.now().isoformat()
                }
                return result
            else:
                logger.error(f"Failed to fetch weather data for {city_name}")
                return None
            
        except Exception as e:
            logger.error(f"Error fetching all data: {e}")
            return None
