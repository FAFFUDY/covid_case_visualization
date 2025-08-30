"""
Module for processing and normalizing COVID-19 data.
"""

import pandas as pd
import numpy as np
import plotly.express as px
from config import RISK_THRESHOLDS

class DataProcessor:
    def __init__(self):
        """Initialize the DataProcessor."""
        pass
    
    def merge_data(self, covid_df, population_df):
        """
        Merge COVID-19 data with population data.
        
        Args:
            covid_df (pd.DataFrame): COVID-19 data
            population_df (pd.DataFrame): Population data
            
        Returns:
            pd.DataFrame: Merged data
        """
        print("COVID columns:", covid_df.columns)
        print("Population columns:", population_df.columns)
        print("COVID sample:", covid_df.head())
        print("Population sample:", population_df.head())

        # Ensure both have 'country_code'
        if 'country_code' not in covid_df.columns:
            if 'countryInfo' in covid_df.columns:
                covid_df['country_code'] = covid_df['countryInfo'].apply(
                    lambda x: x.get('iso3') if isinstance(x, dict) else None
                )
            else:
                raise KeyError("No country_code or countryInfo in COVID data.")

        merged_df = pd.merge(covid_df, population_df, on='country_code', how='inner')
        merged_df = merged_df.rename(columns={'population_y': 'population'})
        print("Merged columns:", merged_df.columns)
        print("Merged sample:", merged_df.head())
        return merged_df
    
    def calculate_metrics(self, df):
        """
        Calculate normalized metrics for each country.
        
        Args:
            df (pd.DataFrame): Merged data
            
        Returns:
            pd.DataFrame: Data with calculated metrics
        """
        # Use population_y from merged data
        df['cases_per_100k'] = (df['cases'] / df['population']) * 100000
        df['deaths_per_100k'] = (df['deaths'] / df['population']) * 100000
        
        # Calculate recovery rate
        df['recovery_rate'] = (df['recovered'] / df['cases']) * 100
        
        # Calculate active cases
        df['active_cases'] = df['cases'] - df['recovered'] - df['deaths']
        
        # Calculate active cases per 100k
        df['active_cases_per_100k'] = (df['active_cases'] / df['population']) * 100000
        
        return df
    
    def assign_risk_levels(self, df):
        """
        Assign risk levels based on the absolute number of cases.
        
        Args:
            df (pd.DataFrame): Data with calculated metrics
            
        Returns:
            pd.DataFrame: Data with risk levels
        """
        conditions = [
            (df['cases'] <= RISK_THRESHOLDS['low']),
            (df['cases'] <= RISK_THRESHOLDS['medium']),
            (df['cases'] <= RISK_THRESHOLDS['high']),
            (df['cases'] <= RISK_THRESHOLDS['very_high']),
            (df['cases'] <= RISK_THRESHOLDS['extreme']),
        ]
        
        choices = ['low', 'medium', 'high', 'very_high', 'extreme']
        
        df['risk_level'] = np.select(conditions, choices, default='extreme')
        
        return df
    
    def process_data(self, covid_df, population_df):
        """
        Process the complete dataset.
        
        Args:
            covid_df (pd.DataFrame): COVID-19 data
            population_df (pd.DataFrame): Population data
            
        Returns:
            pd.DataFrame: Processed data with all metrics
        """
        # Merge data
        merged_df = self.merge_data(covid_df, population_df)
        
        # Calculate metrics
        processed_df = self.calculate_metrics(merged_df)
        
        # Assign risk levels
        processed_df = self.assign_risk_levels(processed_df)
        
        # Clean up the data
        processed_df = processed_df.replace([np.inf, -np.inf], np.nan)
        processed_df = processed_df.fillna(0)
        
        print("Processed data sample:", processed_df.head())
        print("Unique risk levels:", processed_df['risk_level'].unique())
        print("Unique country codes:", processed_df['country_code'].unique()[:10])
        
        return processed_df
    
    # def plot_risk_map(self, df):
        """
        Plot a choropleth map of the risk levels.
        
        Args:
            df (pd.DataFrame): Data with risk levels
            
        Returns:
            None
        """
        fig = px.choropleth(
            df,
            locations="country_code",
            color="cases_per_100k",
            color_continuous_scale="YlOrRd",
            hover_name="country",
            projection="natural earth"
        )
        fig.update_layout(
            coloraxis_colorbar=dict(
                title="Cases per 100k"
            ),
            legend=dict(
                x=0.1,  # left
                y=0.1,  # bottom
                xanchor='left',
                yanchor='bottom',
                bgcolor='rgba(255,255,255,0.7)',
                bordercolor='black',
                borderwidth=1
            )
        )
        fig.write_html("covid_map.html")