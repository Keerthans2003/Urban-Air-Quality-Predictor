"""
AQI Calculator Module
Calculates Air Quality Index using CPCB/US EPA formulas based on pollutant concentrations
"""

import math


class AQICalculator:
    """Calculates AQI using CPCB/US EPA methodology"""
    
    # CPCB AQI Breakpoints (concentration in µg/m³ for most, mg/m³ for CO)
    AQI_BREAKPOINTS = {
        'PM2.5': [
            (0, 30, 0, 50),
            (31, 60, 51, 100),
            (61, 90, 101, 200),
            (91, 120, 201, 300),
            (121, 250, 301, 400),
            (251, 500, 401, 500)
        ],
        'PM10': [
            (0, 50, 0, 50),
            (51, 100, 51, 100),
            (101, 250, 101, 200),
            (251, 350, 201, 300),
            (351, 430, 301, 400),
            (431, 600, 401, 500)
        ],
        'NO2': [
            (0, 40, 0, 50),
            (41, 80, 51, 100),
            (81, 180, 101, 200),
            (181, 280, 201, 300),
            (281, 400, 301, 400),
            (401, 800, 401, 500)
        ],
        'SO2': [
            (0, 40, 0, 50),
            (41, 80, 51, 100),
            (81, 380, 101, 200),
            (381, 800, 201, 300),
            (801, 1200, 301, 400),
            (1201, 1600, 401, 500)
        ],
        'CO': [
            (0, 1, 0, 50),
            (1.1, 2, 51, 100),
            (2.1, 10, 101, 200),
            (10.1, 17, 201, 300),
            (17.1, 34, 301, 400),
            (34.1, 50, 401, 500)
        ],
        'O3': [
            (0, 50, 0, 50),
            (51, 100, 51, 100),
            (101, 168, 101, 200),
            (169, 208, 201, 300),
            (209, 748, 301, 400),
            (749, 1000, 401, 500)
        ]
    }
    
    # CPCB AQI Categories
    AQI_CATEGORIES = {
        'Good': {
            'range': (0, 50),
            'color': '#00E400',
            'description': 'Air quality is satisfactory, and air pollution poses little or no risk.',
            'health_advice': 'Enjoy outdoor activities.'
        },
        'Satisfactory': {
            'range': (51, 100),
            'color': '#FFFF00',
            'description': 'Air quality is acceptable. However, there may be moderate health concern for a very small number of people who are unusually sensitive to air pollution.',
            'health_advice': 'Sensitive individuals should consider reducing prolonged outdoor exertion.'
        },
        'Moderate': {
            'range': (101, 200),
            'color': '#FF7E00',
            'description': 'Members of sensitive groups may experience health effects. The general public is not likely to be affected.',
            'health_advice': 'Sensitive groups should reduce prolonged outdoor exertion.'
        },
        'Poor': {
            'range': (201, 300),
            'color': '#FF0000',
            'description': 'Everyone may begin to experience health effects; members of sensitive groups may experience more serious health effects.',
            'health_advice': 'Everyone should reduce prolonged outdoor exertion.'
        },
        'Very Poor': {
            'range': (301, 400),
            'color': '#8F3F97',
            'description': 'Health warnings of emergency conditions. The entire population is more likely to be affected.',
            'health_advice': 'Everyone should avoid prolonged outdoor exertion.'
        },
        'Severe': {
            'range': (401, 500),
            'color': '#7E0023',
            'description': 'Health alert: everyone may experience more serious health effects.',
            'health_advice': 'Everyone should avoid all outdoor physical activities.'
        }
    }
    
    @classmethod
    def calculate_sub_index(cls, concentration, pollutant):
        """
        Calculate AQI sub-index for a single pollutant
        
        Args:
            concentration: Pollutant concentration in appropriate units
            pollutant: Pollutant name (PM2.5, PM10, NO2, SO2, CO, O3)
            
        Returns:
            AQI sub-index value
        """
        if concentration is None or concentration < 0:
            return None
        
        breakpoints = cls.AQI_BREAKPOINTS.get(pollutant, [])
        
        for bp_low, bp_high, aqi_low, aqi_high in breakpoints:
            if bp_low <= concentration <= bp_high:
                # Linear interpolation formula
                aqi = ((aqi_high - aqi_low) / (bp_high - bp_low)) * (concentration - bp_low) + aqi_low
                return round(aqi)
        
        # If concentration exceeds highest breakpoint
        if breakpoints:
            _, _, aqi_low, aqi_high = breakpoints[-1]
            return aqi_high
        
        return None
    
    @classmethod
    def calculate_aqi(cls, pollutants):
        """
        Calculate overall AQI from pollutant concentrations
        
        Args:
            pollutants: Dictionary with pollutant concentrations
                {
                    'pm25': float (µg/m³),
                    'pm10': float (µg/m³),
                    'no2': float (µg/m³),
                    'so2': float (µg/m³),
                    'co': float (mg/m³),
                    'o3': float (µg/m³)
                }
                
        Returns:
            Dictionary with AQI value, category, and dominant pollutant
        """
        sub_indices = {}
        
        # Calculate sub-index for each pollutant
        pollutant_mapping = {
            'pm25': 'PM2.5',
            'pm10': 'PM10',
            'no2': 'NO2',
            'so2': 'SO2',
            'co': 'CO',
            'o3': 'O3'
        }
        
        for key, pollutant_name in pollutant_mapping.items():
            concentration = pollutants.get(key)
            if concentration is not None:
                sub_index = cls.calculate_sub_index(concentration, pollutant_name)
                if sub_index is not None:
                    sub_indices[pollutant_name] = sub_index
        
        if not sub_indices:
            return None
        
        # Overall AQI is the maximum sub-index
        max_aqi = max(sub_indices.values())
        dominant_pollutant = max(sub_indices, key=sub_indices.get)
        
        # Get category
        category = cls.get_aqi_category(max_aqi)
        
        return {
            'aqi_value': max_aqi,
            'category': category,
            'dominant_pollutant': dominant_pollutant,
            'sub_indices': sub_indices
        }
    
    @classmethod
    def get_aqi_category(cls, aqi_value):
        """
        Get AQI category based on AQI value (CPCB standards)
        
        Args:
            aqi_value: AQI value (0-500)
            
        Returns:
            Category information dictionary
        """
        for category_name, category_info in cls.AQI_CATEGORIES.items():
            low, high = category_info['range']
            if low <= aqi_value <= high:
                return {
                    'name': category_name,
                    'color': category_info['color'],
                    'description': category_info['description'],
                    'health_advice': category_info['health_advice']
                }
        
        # Default to Severe if out of range
        return {
            'name': 'Severe',
            'color': '#7E0023',
            'description': 'Health alert: everyone may experience more serious health effects.',
            'health_advice': 'Everyone should avoid all outdoor physical activities.'
        }
    
    @classmethod
    def get_health_recommendations(cls, aqi_value, category):
        """
        Get detailed health recommendations based on AQI
        
        Args:
            aqi_value: AQI value
            category: Category name
            
        Returns:
            List of health recommendations
        """
        recommendations = []
        sensitive_groups = []
        
        if aqi_value <= 50:
            recommendations = [
                'Air quality is good for outdoor activities',
                'Enjoy outdoor activities freely',
                'No special precautions needed'
            ]
            sensitive_groups = []
            
        elif aqi_value <= 100:
            recommendations = [
                'Air quality is acceptable',
                'Sensitive individuals should consider reducing prolonged outdoor exertion',
                'General public can enjoy outdoor activities'
            ]
            sensitive_groups = [
                'People with respiratory diseases',
                'People with heart disease',
                'Children and elderly',
                'People with asthma'
            ]
            
        elif aqi_value <= 200:
            recommendations = [
                'Sensitive groups should reduce prolonged outdoor exertion',
                'General public can enjoy outdoor activities',
                'Consider reducing heavy outdoor work'
            ]
            sensitive_groups = [
                'People with respiratory diseases',
                'People with heart disease',
                'Children and elderly',
                'People with asthma',
                'Pregnant women'
            ]
            
        elif aqi_value <= 300:
            recommendations = [
                'Everyone should reduce prolonged outdoor exertion',
                'Avoid outdoor activities during peak pollution hours',
                'Use air purifiers indoors',
                'Keep windows closed'
            ]
            sensitive_groups = [
                'People with respiratory diseases',
                'People with heart disease',
                'Children and elderly',
                'People with asthma',
                'Pregnant women',
                'People with diabetes'
            ]
            
        elif aqi_value <= 400:
            recommendations = [
                'Everyone should avoid prolonged outdoor exertion',
                'Stay indoors as much as possible',
                'Use N95 masks when going outside',
                'Avoid all outdoor physical activities',
                'Keep windows and doors closed',
                'Use air purifiers continuously'
            ]
            sensitive_groups = [
                'Everyone - general population affected',
                'People with respiratory diseases',
                'People with heart disease',
                'Children and elderly',
                'People with asthma',
                'Pregnant women'
            ]
            
        else:  # 401-500
            recommendations = [
                'Everyone should avoid all outdoor physical activities',
                'Stay indoors at all times',
                'Use N95 or N99 masks when absolutely necessary to go outside',
                'Keep all windows and doors closed',
                'Use air purifiers continuously',
                'Avoid areas with high traffic',
                'Seek medical attention if experiencing symptoms'
            ]
            sensitive_groups = [
                'Everyone - emergency conditions',
                'People with respiratory diseases',
                'People with heart disease',
                'Children and elderly',
                'People with asthma',
                'Pregnant women'
            ]
        
        return {
            'recommendations': recommendations,
            'sensitive_groups': sensitive_groups
        }
