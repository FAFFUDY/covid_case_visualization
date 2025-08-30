"""
Module for collecting COVID-19 and population data from various APIs.
"""

import os
import json
import time
import requests 
import pandas as pd 
import re
import numpy as np
from datetime import datetime
from config import (
    COVID_API_BASE_URL,
    POPULATION_API_URL,
    CACHE_DIR,
    DATA_CACHE_FILE,
    POPULATION_CACHE_FILE,
    DATA_REFRESH_INTERVAL
)
import plotly.express as px

# Set data refresh interval to 60 seconds
DATA_REFRESH_INTERVAL = 60  

class DataCollector:
    def __init__(self):
        """Initialize the DataCollector with cache directory setup."""
        self._setup_cache()
        
    def _setup_cache(self):
        """Create cache directory if it doesn't exist."""
        if not os.path.exists(CACHE_DIR):
            os.makedirs(CACHE_DIR)
            
    def _is_cache_valid(self, cache_file):
        """Check if cached data is still valid based on refresh interval."""
        cache_path = os.path.join(CACHE_DIR, cache_file)
        if not os.path.exists(cache_path):
            return False
        
        file_age = time.time() - os.path.getmtime(cache_path)
        return file_age < DATA_REFRESH_INTERVAL
    
    def _save_to_cache(self, data, cache_file):
        """Save data to cache file."""
        cache_path = os.path.join(CACHE_DIR, cache_file)
        with open(cache_path, 'w') as f:
            json.dump(data, f)
            
    def _load_from_cache(self, cache_file):
        """Load data from cache file."""
        cache_path = os.path.join(CACHE_DIR, cache_file)
        with open(cache_path, 'r') as f:
            return json.load(f)
    
    def get_covid_data(self):
        """
        Fetch COVID-19 data from the API or cache.
        Returns a pandas DataFrame with the data.
        """
        try:
            response = requests.get(f"{COVID_API_BASE_URL}/countries")
            response.raise_for_status()
            data = response.json()
            df = pd.DataFrame(data)
            print("Fetched COVID data:", df.head())
            return df
        except requests.RequestException as e:
            print(f"Error fetching COVID-19 data: {e}")
            return pd.DataFrame()

    def get_population_data(self):
        """
        Fetch population data from World Bank API or cache.
        Returns a pandas DataFrame with the data.
        """
        # Try up to 5 previous years to find available data
        for year_offset in range(1, 6):
            year = datetime.now().year - year_offset
            print(f"Trying to fetch population data for year {year}...")
            try:
                response = requests.get(POPULATION_API_URL, params={
                    'format': 'json',
                    'per_page': 300,
                    'date': year
                })
                response.raise_for_status()
                data = response.json()
                if len(data) < 2:
                    continue
                data = data[1]
                population_data = {
                    item['countryiso3code']: item['value']
                    for item in data
                    if item['value'] is not None and re.fullmatch(r'[A-Z]{3}', str(item['countryiso3code']))
                }
                if population_data:
                    df = pd.DataFrame(list(population_data.items()), columns=['country_code', 'population'])
                    print("Fetched population data:", df.head())
                    return df
            except requests.RequestException as e:
                print(f"Error fetching population data for year {year}: {e}")
        print("Failed to fetch population data for the last 5 years.")
        return pd.DataFrame()

    def plot_covid_data(self, df):
        """
        Create a heatmap-style choropleth map of COVID-19 cases per 100k by country.

        df: DataFrame containing COVID-19 data with 'country_code' and 'cases_per_100k' columns.
        """
        if 'cases_per_100k' not in df.columns:
            print("cases_per_100k column not found in DataFrame.")
            return

        print("Data sample for plotting:", df.head())
        print("Unique country codes:", df['country_code'].unique()[:10])
        print("Cases per 100k stats:", df['cases_per_100k'].describe())

        df['cases_per_100k_log'] = np.log10(df['cases_per_100k'] + 1)

        fig = px.choropleth(
            df,
            locations="country_code",
            color="cases_per_100k_log",
            color_continuous_scale="YlOrRd",
            hover_name="country",
            projection="natural earth",
            title="COVID-19 Cases per 100,000 People (log scale)"
        )
        fig.update_layout(
            coloraxis_colorbar=dict(
                title="Log10(Cases per 100k)"
            )
        )

        fig.write_html("covid_map.html")
