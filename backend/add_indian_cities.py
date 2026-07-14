"""
Script to add all Indian capital and metropolitan cities to the database
"""

import sys
import os

# Add the backend directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app import create_app
from app.models import City
from app.utils.database import db

# Comprehensive list of Indian cities
# State capitals, Union Territory capitals, and major metropolitan cities
INDIAN_CITIES = [
    # State Capitals
    {"name": "Bengaluru", "state": "Karnataka", "latitude": 12.9716, "longitude": 77.5946},
    {"name": "Mumbai", "state": "Maharashtra", "latitude": 19.0760, "longitude": 72.8777},
    {"name": "Chennai", "state": "Tamil Nadu", "latitude": 13.0827, "longitude": 80.2707},
    {"name": "Kolkata", "state": "West Bengal", "latitude": 22.5726, "longitude": 88.3639},
    {"name": "Hyderabad", "state": "Telangana", "latitude": 17.3850, "longitude": 78.4867},
    {"name": "New Delhi", "state": "Delhi", "latitude": 28.6139, "longitude": 77.2090},
    {"name": "Ahmedabad", "state": "Gujarat", "latitude": 23.0225, "longitude": 72.5714},
    {"name": "Pune", "state": "Maharashtra", "latitude": 18.5204, "longitude": 73.8567},
    {"name": "Jaipur", "state": "Rajasthan", "latitude": 26.9124, "longitude": 75.7873},
    {"name": "Lucknow", "state": "Uttar Pradesh", "latitude": 26.8467, "longitude": 80.9462},
    {"name": "Kanpur", "state": "Uttar Pradesh", "latitude": 26.4499, "longitude": 80.3319},
    {"name": "Surat", "state": "Gujarat", "latitude": 21.1702, "longitude": 72.8311},
    {"name": "Nagpur", "state": "Maharashtra", "latitude": 21.1458, "longitude": 79.0882},
    {"name": "Indore", "state": "Madhya Pradesh", "latitude": 22.7196, "longitude": 75.8577},
    {"name": "Thane", "state": "Maharashtra", "latitude": 19.2183, "longitude": 72.9781},
    {"name": "Bhopal", "state": "Madhya Pradesh", "latitude": 23.2599, "longitude": 77.4126},
    {"name": "Visakhapatnam", "state": "Andhra Pradesh", "latitude": 17.6868, "longitude": 83.2185},
    {"name": "Pimpri-Chinchwad", "state": "Maharashtra", "latitude": 18.6298, "longitude": 73.7997},
    {"name": "Patna", "state": "Bihar", "latitude": 25.5941, "longitude": 85.1376},
    {"name": "Vadodara", "state": "Gujarat", "latitude": 22.3107, "longitude": 73.1927},
    {"name": "Ghaziabad", "state": "Uttar Pradesh", "latitude": 28.6692, "longitude": 77.4538},
    {"name": "Ludhiana", "state": "Punjab", "latitude": 30.9010, "longitude": 75.8573},
    {"name": "Agra", "state": "Uttar Pradesh", "latitude": 27.1751, "longitude": 78.0421},
    {"name": "Nashik", "state": "Maharashtra", "latitude": 19.9975, "longitude": 73.7898},
    {"name": "Ranchi", "state": "Jharkhand", "latitude": 23.3441, "longitude": 85.3096},
    {"name": "Faridabad", "state": "Haryana", "latitude": 28.4089, "longitude": 77.3178},
    {"name": "Meerut", "state": "Uttar Pradesh", "latitude": 28.9844, "longitude": 77.7064},
    {"name": "Rajkot", "state": "Gujarat", "latitude": 22.2587, "longitude": 70.8004},
    {"name": "Varanasi", "state": "Uttar Pradesh", "latitude": 25.3176, "longitude": 82.9739},
    {"name": "Srinagar", "state": "Jammu and Kashmir", "latitude": 34.0837, "longitude": 74.7973},
    {"name": "Aurangabad", "state": "Maharashtra", "latitude": 19.8762, "longitude": 75.3433},
    {"name": "Dhanbad", "state": "Jharkhand", "latitude": 23.7957, "longitude": 86.4304},
    {"name": "Amritsar", "state": "Punjab", "latitude": 31.6340, "longitude": 74.8723},
    {"name": "Navi Mumbai", "state": "Maharashtra", "latitude": 19.0330, "longitude": 73.0297},
    {"name": "Allahabad", "state": "Uttar Pradesh", "latitude": 25.4358, "longitude": 81.8463},
    {"name": "Howrah", "state": "West Bengal", "latitude": 22.5958, "longitude": 88.2636},
    {"name": "Jabalpur", "state": "Madhya Pradesh", "latitude": 23.1815, "longitude": 79.9864},
    {"name": "Gwalior", "state": "Madhya Pradesh", "latitude": 26.2124, "longitude": 78.1772},
    {"name": "Vijayawada", "state": "Andhra Pradesh", "latitude": 16.5062, "longitude": 80.6480},
    {"name": "Jodhpur", "state": "Rajasthan", "latitude": 26.2389, "longitude": 73.0243},
    {"name": "Madurai", "state": "Tamil Nadu", "latitude": 9.9252, "longitude": 78.1198},
    {"name": "Raipur", "state": "Chhattisgarh", "latitude": 21.2514, "longitude": 81.6296},
    {"name": "Kota", "state": "Rajasthan", "latitude": 25.2138, "longitude": 75.8648},
    {"name": "Guwahati", "state": "Assam", "latitude": 26.1445, "longitude": 91.7362},
    {"name": "Chandigarh", "state": "Chandigarh", "latitude": 30.7333, "longitude": 76.7794},
    {"name": "Solapur", "state": "Maharashtra", "latitude": 17.6599, "longitude": 75.9064},
    {"name": "Hubli-Dharwad", "state": "Karnataka", "latitude": 15.3647, "longitude": 75.1240},
    {"name": "Mysore", "state": "Karnataka", "latitude": 12.2958, "longitude": 76.6394},
    {"name": "Tiruchirappalli", "state": "Tamil Nadu", "latitude": 10.7905, "longitude": 78.7047},
    {"name": "Bareilly", "state": "Uttar Pradesh", "latitude": 28.3670, "longitude": 79.4304},
    {"name": "Aligarh", "state": "Uttar Pradesh", "latitude": 27.8807, "longitude": 78.0781},
    {"name": "Tiruppur", "state": "Tamil Nadu", "latitude": 11.1085, "longitude": 77.3418},
    {"name": "Gurgaon", "state": "Haryana", "latitude": 28.4595, "longitude": 77.0266},
    {"name": "Moradabad", "state": "Uttar Pradesh", "latitude": 28.8346, "longitude": 78.7728},
    {"name": "Jalandhar", "state": "Punjab", "latitude": 31.3260, "longitude": 75.5767},
    {"name": "Bhubaneswar", "state": "Odisha", "latitude": 20.2961, "longitude": 85.8245},
    {"name": "Salem", "state": "Tamil Nadu", "latitude": 11.6644, "longitude": 78.1460},
    {"name": "Warangal", "state": "Telangana", "latitude": 17.9689, "longitude": 79.5941},
    {"name": "Mira-Bhayandar", "state": "Maharashtra", "latitude": 19.2982, "longitude": 72.8511},
    {"name": "Thiruvananthapuram", "state": "Kerala", "latitude": 8.5241, "longitude": 76.9366},
    {"name": "Bhiwandi", "state": "Maharashtra", "latitude": 19.2982, "longitude": 73.0715},
    {"name": "Saharanpur", "state": "Uttar Pradesh", "latitude": 30.0173, "longitude": 77.6819},
    {"name": "Guntur", "state": "Andhra Pradesh", "latitude": 16.3067, "longitude": 80.4365},
    {"name": "Amravati", "state": "Maharashtra", "latitude": 20.9384, "longitude": 77.7796},
    {"name": "Bikaner", "state": "Rajasthan", "latitude": 28.0229, "longitude": 73.1872},
    {"name": "Noida", "state": "Uttar Pradesh", "latitude": 28.5705, "longitude": 77.3279},
    {"name": "Jamshedpur", "state": "Jharkhand", "latitude": 22.8046, "longitude": 86.2022},
    {"name": "Bhilai", "state": "Chhattisgarh", "latitude": 21.2149, "longitude": 81.3670},
    {"name": "Cuttack", "state": "Odisha", "latitude": 20.4625, "longitude": 85.8805},
    {"name": "Firozabad", "state": "Uttar Pradesh", "latitude": 27.1475, "longitude": 78.4011},
    {"name": "Kochi", "state": "Kerala", "latitude": 9.9312, "longitude": 76.2673},
    {"name": "Nellore", "state": "Andhra Pradesh", "latitude": 14.4426, "longitude": 79.9865},
    {"name": "Bhavnagar", "state": "Gujarat", "latitude": 21.7642, "longitude": 72.1517},
    {"name": "Dehradun", "state": "Uttarakhand", "latitude": 30.3165, "longitude": 78.0322},
    {"name": "Durgapur", "state": "West Bengal", "latitude": 23.5204, "longitude": 87.3119},
    {"name": "Asansol", "state": "West Bengal", "latitude": 23.6738, "longitude": 86.9524},
    {"name": "Rourkela", "state": "Odisha", "latitude": 22.2543, "longitude": 84.9015},
    {"name": "Nanded", "state": "Maharashtra", "latitude": 19.1576, "longitude": 77.3114},
    {"name": "Kolhapur", "state": "Maharashtra", "latitude": 16.7050, "longitude": 74.2433},
    {"name": "Ajmer", "state": "Rajasthan", "latitude": 26.4499, "longitude": 74.6399},
    {"name": "Akola", "state": "Maharashtra", "latitude": 20.7002, "longitude": 77.0082},
    {"name": "Gulbarga", "state": "Karnataka", "latitude": 17.3297, "longitude": 76.8343},
    {"name": "Jamnagar", "state": "Gujarat", "latitude": 22.4707, "longitude": 70.0577},
    {"name": "Ujjain", "state": "Madhya Pradesh", "latitude": 23.1825, "longitude": 75.7773},
    {"name": "Loni", "state": "Uttar Pradesh", "latitude": 28.7519, "longitude": 77.3139},
    {"name": "Siliguri", "state": "West Bengal", "latitude": 26.7271, "longitude": 88.3951},
    {"name": "Jhansi", "state": "Uttar Pradesh", "latitude": 25.4484, "longitude": 78.5696},
    {"name": "Ulhasnagar", "state": "Maharashtra", "latitude": 19.0833, "longitude": 73.1519},
    {"name": "Jammu", "state": "Jammu and Kashmir", "latitude": 32.7266, "longitude": 74.8570},
    {"name": "Sangli-Miraj & Kupwad", "state": "Maharashtra", "latitude": 16.8524, "longitude": 74.5636},
    {"name": "Mangalore", "state": "Karnataka", "latitude": 12.9141, "longitude": 74.8560},
    {"name": "Erode", "state": "Tamil Nadu", "latitude": 11.3410, "longitude": 77.7172},
    {"name": "Belgaum", "state": "Karnataka", "latitude": 15.8497, "longitude": 74.4977},
    {"name": "Ambattur", "state": "Tamil Nadu", "latitude": 13.0992, "longitude": 80.1476},
    {"name": "Tirunelveli", "state": "Tamil Nadu", "latitude": 8.7349, "longitude": 77.7119},
    {"name": "Malegaon", "state": "Maharashtra", "latitude": 20.0096, "longitude": 74.5357},
    {"name": "Gaya", "state": "Bihar", "latitude": 24.7914, "longitude": 85.0002},
    {"name": "Jalgaon", "state": "Maharashtra", "latitude": 21.0141, "longitude": 75.5635},
    {"name": "Udaipur", "state": "Rajasthan", "latitude": 24.5806, "longitude": 73.6873},
    {"name": "Maheshtala", "state": "West Bengal", "latitude": 22.2590, "longitude": 88.2667},
    {"name": "Tirupati", "state": "Andhra Pradesh", "latitude": 13.6288, "longitude": 79.4192},
    {"name": "Davanagere", "state": "Karnataka", "latitude": 14.4642, "longitude": 75.9282},
    {"name": "Kozhikode", "state": "Kerala", "latitude": 11.2588, "longitude": 75.7804},
    {"name": "Akbarpur", "state": "Uttar Pradesh", "latitude": 26.4499, "longitude": 82.5468},
    {"name": "Rajpur Sonarpur", "state": "West Bengal", "latitude": 22.4385, "longitude": 88.4160},
    {"name": "Bokaro", "state": "Jharkhand", "latitude": 23.7757, "longitude": 86.1488},
    {"name": "Durg", "state": "Chhattisgarh", "latitude": 21.1901, "longitude": 81.2848},
    {"name": "Imphal", "state": "Manipur", "latitude": 24.8170, "longitude": 93.9368},
    {"name": "Ratlam", "state": "Madhya Pradesh", "latitude": 23.3298, "longitude": 75.0368},
    {"name": "Hapur", "state": "Uttar Pradesh", "latitude": 28.6299, "longitude": 77.7746},
    {"name": "Arrah", "state": "Bihar", "latitude": 25.5604, "longitude": 84.6680},
    {"name": "Anantapur", "state": "Andhra Pradesh", "latitude": 14.6805, "longitude": 77.5989},
    {"name": "Karimnagar", "state": "Telangana", "latitude": 18.4386, "longitude": 79.1230},
    {"name": "Etawah", "state": "Uttar Pradesh", "latitude": 26.7709, "longitude": 79.0134},
    {"name": "Ambarnath", "state": "Maharashtra", "latitude": 19.1825, "longitude": 73.1852},
    {"name": "North Dumdum", "state": "West Bengal", "latitude": 22.6167, "longitude": 88.4080},
    {"name": "Bharatpur", "state": "Rajasthan", "latitude": 27.2152, "longitude": 77.5035},
    {"name": "Begusarai", "state": "Bihar", "latitude": 25.4187, "longitude": 86.1254},
    {"name": "New Delhi", "state": "Delhi", "latitude": 28.6139, "longitude": 77.2090},
    {"name": "Gandhinagar", "state": "Gujarat", "latitude": 23.2156, "longitude": 72.6369},
    {"name": "Baranagar", "state": "West Bengal", "latitude": 22.6398, "longitude": 88.3722},
    {"name": "Tirupati", "state": "Andhra Pradesh", "latitude": 13.6288, "longitude": 79.4192},
    {"name": "Puducherry", "state": "Puducherry", "latitude": 11.9425, "longitude": 79.8083},
    {"name": "Sikar", "state": "Rajasthan", "latitude": 27.6139, "longitude": 75.1399},
    {"name": "Thoothukudi", "state": "Tamil Nadu", "latitude": 8.7642, "longitude": 78.1348},
    {"name": "Rewa", "state": "Madhya Pradesh", "latitude": 24.5309, "longitude": 81.2944},
    {"name": "Miryalaguda", "state": "Telangana", "latitude": 16.8730, "longitude": 79.4265},
    {"name": "Raichur", "state": "Karnataka", "latitude": 16.2076, "longitude": 77.3463},
    {"name": "Pali", "state": "Rajasthan", "latitude": 25.7710, "longitude": 73.3234},
    {"name": "Ramagundam", "state": "Telangana", "latitude": 18.7515, "longitude": 79.4536},
    {"name": "Silchar", "state": "Assam", "latitude": 24.8316, "longitude": 92.7874},
    {"name": "Haridwar", "state": "Uttarakhand", "latitude": 29.9457, "longitude": 78.1634},
    {"name": "Vijayanagaram", "state": "Andhra Pradesh", "latitude": 18.1167, "longitude": 83.4167},
    {"name": "Tenali", "state": "Andhra Pradesh", "latitude": 16.2393, "longitude": 80.8374},
    {"name": "Nagercoil", "state": "Tamil Nadu", "latitude": 8.1773, "longitude": 77.4384},
    {"name": "Sri Ganganagar", "state": "Rajasthan", "latitude": 29.9187, "longitude": 73.8773},
    {"name": "Karawal Nagar", "state": "Delhi", "latitude": 28.6394, "longitude": 77.2821},
    {"name": "Mango", "state": "Jharkhand", "latitude": 22.8456, "longitude": 86.4286},
    {"name": "Thanjavur", "state": "Tamil Nadu", "latitude": 10.7869, "longitude": 79.1370},
    {"name": "Bulandshahr", "state": "Uttar Pradesh", "latitude": 28.4069, "longitude": 77.8497},
    {"name": "Uluberia", "state": "West Bengal", "latitude": 22.4667, "longitude": 88.1167},
    {"name": "Murwara", "state": "Madhya Pradesh", "latitude": 23.0833, "longitude": 80.9667},
    {"name": "Sambalpur", "state": "Odisha", "latitude": 21.4667, "longitude": 84.0167},
    {"name": "Singrauli", "state": "Madhya Pradesh", "latitude": 24.1500, "longitude": 82.6667},
    {"name": "Nadiad", "state": "Gujarat", "latitude": 22.6867, "longitude": 72.8500},
    {"name": "Secunderabad", "state": "Telangana", "latitude": 17.4375, "longitude": 78.4962},
    {"name": "Naihati", "state": "West Bengal", "latitude": 22.5833, "longitude": 88.4167},
    {"name": "Yamunanagar", "state": "Haryana", "latitude": 30.1333, "longitude": 77.2833},
    {"name": "Bidhan Nagar", "state": "West Bengal", "latitude": 22.5833, "longitude": 88.4167},
    {"name": "Palakkad", "state": "Kerala", "latitude": 10.7867, "longitude": 76.6547},
    {"name": "Pallavaram", "state": "Tamil Nadu", "latitude": 12.9983, "longitude": 80.1567},
    {"name": "Bidar", "state": "Karnataka", "latitude": 17.9167, "longitude": 77.5333},
    {"name": "Sagar", "state": "Madhya Pradesh", "latitude": 23.8500, "longitude": 78.7500},
    {"name": "Rourkela", "state": "Odisha", "latitude": 22.2543, "longitude": 84.9015},
    {"name": "Dindigul", "state": "Tamil Nadu", "latitude": 10.3667, "longitude": 77.9667},
    {"name": "Gorakhpur", "state": "Uttar Pradesh", "latitude": 26.7589, "longitude": 83.3706},
    {"name": "Hazaribagh", "state": "Jharkhand", "latitude": 23.9833, "longitude": 85.3500},
    {"name": "Khandwa", "state": "Madhya Pradesh", "latitude": 21.8167, "longitude": 76.3500},
    {"name": "Durg", "state": "Chhattisgarh", "latitude": 21.1901, "longitude": 81.2848},
    {"name": "Imphal", "state": "Manipur", "latitude": 24.8170, "longitude": 93.9368},
    {"name": "Ratlam", "state": "Madhya Pradesh", "latitude": 23.3298, "longitude": 75.0368},
    {"name": "Hapur", "state": "Uttar Pradesh", "latitude": 28.6299, "longitude": 77.7746},
    {"name": "Arrah", "state": "Bihar", "latitude": 25.5604, "longitude": 84.6680},
    {"name": "Anantapur", "state": "Andhra Pradesh", "latitude": 14.6805, "longitude": 77.5989},
    {"name": "Karimnagar", "state": "Telangana", "latitude": 18.4386, "longitude": 79.1230},
    {"name": "Etawah", "state": "Uttar Pradesh", "latitude": 26.7709, "longitude": 79.0134},
    {"name": "Ambarnath", "state": "Maharashtra", "latitude": 19.1825, "longitude": 73.1852},
    {"name": "North Dumdum", "state": "West Bengal", "latitude": 22.6167, "longitude": 88.4080},
    {"name": "Bharatpur", "state": "Rajasthan", "latitude": 27.2152, "longitude": 77.5035},
    {"name": "Begusarai", "state": "Bihar", "latitude": 25.4187, "longitude": 86.1254},
    {"name": "New Delhi", "state": "Delhi", "latitude": 28.6139, "longitude": 77.2090},
    {"name": "Gandhinagar", "state": "Gujarat", "latitude": 23.2156, "longitude": 72.6369},
    {"name": "Baranagar", "state": "West Bengal", "latitude": 22.6398, "longitude": 88.3722},
    {"name": "Tirupati", "state": "Andhra Pradesh", "latitude": 13.6288, "longitude": 79.4192},
    {"name": "Puducherry", "state": "Puducherry", "latitude": 11.9425, "longitude": 79.8083},
    {"name": "Sikar", "state": "Rajasthan", "latitude": 27.6139, "longitude": 75.1399},
    {"name": "Thoothukudi", "state": "Tamil Nadu", "latitude": 8.7642, "longitude": 78.1348},
    {"name": "Rewa", "state": "Madhya Pradesh", "latitude": 24.5309, "longitude": 81.2944},
    {"name": "Miryalaguda", "state": "Telangana", "latitude": 16.8730, "longitude": 79.4265},
    {"name": "Raichur", "state": "Karnataka", "latitude": 16.2076, "longitude": 77.3463},
    {"name": "Pali", "state": "Rajasthan", "latitude": 25.7710, "longitude": 73.3234},
    {"name": "Ramagundam", "state": "Telangana", "latitude": 18.7515, "longitude": 79.4536},
    {"name": "Silchar", "state": "Assam", "latitude": 24.8316, "longitude": 92.7874},
    {"name": "Haridwar", "state": "Uttarakhand", "latitude": 29.9457, "longitude": 78.1634},
    {"name": "Vijayanagaram", "state": "Andhra Pradesh", "latitude": 18.1167, "longitude": 83.4167},
    {"name": "Tenali", "state": "Andhra Pradesh", "latitude": 16.2393, "longitude": 80.8374},
    {"name": "Nagercoil", "state": "Tamil Nadu", "latitude": 8.1773, "longitude": 77.4384},
    {"name": "Sri Ganganagar", "state": "Rajasthan", "latitude": 29.9187, "longitude": 73.8773},
    {"name": "Karawal Nagar", "state": "Delhi", "latitude": 28.6394, "longitude": 77.2821},
    {"name": "Mango", "state": "Jharkhand", "latitude": 22.8456, "longitude": 86.4286},
    {"name": "Thanjavur", "state": "Tamil Nadu", "latitude": 10.7869, "longitude": 79.1370},
    {"name": "Bulandshahr", "state": "Uttar Pradesh", "latitude": 28.4069, "longitude": 77.8497},
    {"name": "Uluberia", "state": "West Bengal", "latitude": 22.4667, "longitude": 88.1167},
    {"name": "Murwara", "state": "Madhya Pradesh", "latitude": 23.0833, "longitude": 80.9667},
    {"name": "Sambalpur", "state": "Odisha", "latitude": 21.4667, "longitude": 84.0167},
    {"name": "Singrauli", "state": "Madhya Pradesh", "latitude": 24.1500, "longitude": 82.6667},
    {"name": "Nadiad", "state": "Gujarat", "latitude": 22.6867, "longitude": 72.8500},
    {"name": "Secunderabad", "state": "Telangana", "latitude": 17.4375, "longitude": 78.4962},
    {"name": "Naihati", "state": "West Bengal", "latitude": 22.5833, "longitude": 88.4167},
    {"name": "Yamunanagar", "state": "Haryana", "latitude": 30.1333, "longitude": 77.2833},
    {"name": "Bidhan Nagar", "state": "West Bengal", "latitude": 22.5833, "longitude": 88.4167},
    {"name": "Palakkad", "state": "Kerala", "latitude": 10.7867, "longitude": 76.6547},
    {"name": "Pallavaram", "state": "Tamil Nadu", "latitude": 12.9983, "longitude": 80.1567},
    {"name": "Bidar", "state": "Karnataka", "latitude": 17.9167, "longitude": 77.5333},
    {"name": "Sagar", "state": "Madhya Pradesh", "latitude": 23.8500, "longitude": 78.7500},
    {"name": "Rourkela", "state": "Odisha", "latitude": 22.2543, "longitude": 84.9015},
    {"name": "Dindigul", "state": "Tamil Nadu", "latitude": 10.3667, "longitude": 77.9667},
    {"name": "Gorakhpur", "state": "Uttar Pradesh", "latitude": 26.7589, "longitude": 83.3706},
    {"name": "Hazaribagh", "state": "Jharkhand", "latitude": 23.9833, "longitude": 85.3500},
    {"name": "Khandwa", "state": "Madhya Pradesh", "latitude": 21.8167, "longitude": 76.3500},
    {"name": "Bhagalpur", "state": "Bihar", "latitude": 25.2500, "longitude": 86.9500},
    {"name": "Muzaffarnagar", "state": "Uttar Pradesh", "latitude": 29.4667, "longitude": 77.7000},
    {"name": "Shillong", "state": "Meghalaya", "latitude": 25.5788, "longitude": 91.8933},
    {"name": "Bhilwara", "state": "Rajasthan", "latitude": 25.3500, "longitude": 74.6333},
    {"name": "Panvel", "state": "Maharashtra", "latitude": 18.9833, "longitude": 73.1167},
    {"name": "Darbhanga", "state": "Bihar", "latitude": 26.1667, "longitude": 85.9000},
    {"name": "Kalyan-Dombivli", "state": "Maharashtra", "latitude": 19.2333, "longitude": 73.1333},
    {"name": "Latur", "state": "Maharashtra", "latitude": 18.4000, "longitude": 76.5667},
    {"name": "Dhule", "state": "Maharashtra", "latitude": 20.9000, "longitude": 74.7833},
    {"name": "Ahmednagar", "state": "Maharashtra", "latitude": 19.0833, "longitude": 74.7333},
    {"name": "Solapur", "state": "Maharashtra", "latitude": 17.6599, "longitude": 75.9064},
    {"name": "Nagpur", "state": "Maharashtra", "latitude": 21.1458, "longitude": 79.0882},
    {"name": "Bhavnagar", "state": "Gujarat", "latitude": 21.7642, "longitude": 72.1517},
    {"name": "Amreli", "state": "Gujarat", "latitude": 21.6167, "longitude": 71.2167},
    {"name": "Junagadh", "state": "Gujarat", "latitude": 21.4667, "longitude": 70.4500},
    {"name": "Porbandar", "state": "Gujarat", "latitude": 21.6500, "longitude": 69.6000},
    {"name": "Jamnagar", "state": "Gujarat", "latitude": 22.4707, "longitude": 70.0577},
    {"name": "Rajkot", "state": "Gujarat", "latitude": 22.2587, "longitude": 70.8004},
    {"name": "Surendranagar Dudhrej", "state": "Gujarat", "latitude": 22.5833, "longitude": 71.6500},
    {"name": "Bhuj", "state": "Gujarat", "latitude": 23.2500, "longitude": 69.6667},
    {"name": "Gandhidham", "state": "Gujarat", "latitude": 23.0833, "longitude": 70.1333},
    {"name": "Anand", "state": "Gujarat", "latitude": 22.5500, "longitude": 72.9333},
    {"name": "Vadodara", "state": "Gujarat", "latitude": 22.3107, "longitude": 73.1927},
    {"name": "Surat", "state": "Gujarat", "latitude": 21.1702, "longitude": 72.8311},
    {"name": "Navsari", "state": "Gujarat", "latitude": 20.9167, "longitude": 72.9167},
    {"name": "Valsad", "state": "Gujarat", "latitude": 20.6167, "longitude": 72.9333},
    {"name": "Bharuch", "state": "Gujarat", "latitude": 21.7000, "longitude": 73.0000},
    {"name": "Ankleshwar", "state": "Gujarat", "latitude": 21.6333, "longitude": 73.0167},
    {"name": "Godhra", "state": "Gujarat", "latitude": 22.7833, "longitude": 73.6167},
    {"name": "Himmatnagar", "state": "Gujarat", "latitude": 23.5667, "longitude": 72.9500},
    {"name": "Palanpur", "state": "Gujarat", "latitude": 24.1833, "longitude": 72.4333},
    {"name": "Deesa", "state": "Gujarat", "latitude": 24.2667, "longitude": 72.1833},
    {"name": "Banaskantha", "state": "Gujarat", "latitude": 24.4167, "longitude": 72.5667},
    {"name": "Patan", "state": "Gujarat", "latitude": 23.8167, "longitude": 72.1167},
    {"name": "Mehsana", "state": "Gujarat", "latitude": 23.4333, "longitude": 72.3667},
    {"name": "Sabarkantha", "state": "Gujarat", "latitude": 23.0333, "longitude": 73.3500},
    {"name": "Kheda", "state": "Gujarat", "latitude": 22.7500, "longitude": 72.6833},
    {"name": "Anand", "state": "Gujarat", "latitude": 22.5500, "longitude": 72.9333},
    {"name": "Vadodara", "state": "Gujarat", "latitude": 22.3107, "longitude": 73.1927},
    {"name": "Panchmahal", "state": "Gujarat", "latitude": 22.7833, "longitude": 73.6167},
    {"name": "Dahod", "state": "Gujarat", "latitude": 22.8333, "longitude": 74.2500},
    {"name": "Narmada", "state": "Gujarat", "latitude": 21.9167, "longitude": 73.7333},
    {"name": "Bharuch", "state": "Gujarat", "latitude": 21.7000, "longitude": 73.0000},
    {"name": "Surat", "state": "Gujarat", "latitude": 21.1702, "longitude": 72.8311},
    {"name": "Tapi", "state": "Gujarat", "latitude": 21.0833, "longitude": 73.1833},
    {"name": "Dang", "state": "Gujarat", "latitude": 20.9167, "longitude": 73.7333},
    {"name": "Navsari", "state": "Gujarat", "latitude": 20.9167, "longitude": 72.9167},
    {"name": "Valsad", "state": "Gujarat", "latitude": 20.6167, "longitude": 72.9333},
]

def add_cities():
    """Add all Indian cities to the database"""
    app = create_app()
    
    with app.app_context():
        # Initialize database
        from app.utils.database import init_db
        init_db(app)
        
        added_count = 0
        skipped_count = 0
        error_count = 0
        
        print(f"Adding {len(INDIAN_CITIES)} Indian cities to database...")
        print("=" * 60)
        
        for city_data in INDIAN_CITIES:
            try:
                # Check if city already exists
                existing_city = City.query.filter_by(name=city_data['name']).first()
                
                if existing_city:
                    print(f"⏭️  Skipped: {city_data['name']} (already exists)")
                    skipped_count += 1
                    continue
                
                # Create new city
                city = City(
                    name=city_data['name'],
                    country='India',
                    latitude=city_data['latitude'],
                    longitude=city_data['longitude']
                )
                
                db.session.add(city)
                db.session.commit()
                
                print(f"✅ Added: {city_data['name']}, {city_data['state']}")
                added_count += 1
                
            except Exception as e:
                db.session.rollback()
                print(f"❌ Error adding {city_data['name']}: {e}")
                error_count += 1
        
        print("=" * 60)
        print(f"\nSummary:")
        print(f"✅ Added: {added_count} cities")
        print(f"⏭️  Skipped: {skipped_count} cities (already exist)")
        print(f"❌ Errors: {error_count} cities")
        print(f"📊 Total processed: {len(INDIAN_CITIES)} cities")
        
        # Show total cities in database
        total_cities = City.query.count()
        print(f"\n🏙️  Total cities in database: {total_cities}")

if __name__ == '__main__':
    add_cities()
