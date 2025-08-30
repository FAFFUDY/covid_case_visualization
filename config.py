"""
Configuration settings for the COVID-19 visualization project.
"""

# API Endpoints
COVID_API_BASE_URL = "https://disease.sh/v3/covid-19"
POPULATION_API_URL = "https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL"
# POPULATION_API_URL = "http://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL"

# Risk Level Thresholds (cases per 100k)
RISK_THRESHOLDS = {
    'low': 10,
    'medium': 50,
    'high': 100,
    'very_high': 500,
    'extreme': 1000
}

# Color Scheme for Risk Levels
# RISK_COLORS = {
#     'low': '#00FF00',      # Green
#     'medium': '#FFFF00',   # Yellow
#     'high': '#FFA500',     # Orange
#     'very_high': '#FF0000' ,# Red
#     'extreme': '#9800F6'   # Purple
# }

RISK_COLORS = {
    'low': '#FF0000',      # Green
    'medium': '#FF0000',   # Yellow
    'high': '#FF0000',     # Orange
    'very_high': '#FF0000' ,# Red
    'extreme': '#FF0000'   # Purple
}

# Map Settings
MAP_CENTER = [20, 0]  # Default center of the map
MAP_ZOOM = 2          # Default zoom level

# Data Refresh Settings
DATA_REFRESH_INTERVAL = 3600  # Refresh data every hour (in seconds)

# File Paths
CACHE_DIR = "cache"
DATA_CACHE_FILE = "covid_data_cache.json"
POPULATION_CACHE_FILE = "population_data_cache.json" 