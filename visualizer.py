"""
Module for creating interactive map visualizations of COVID-19 data.
"""

import folium
from folium.plugins import MarkerCluster, HeatMap
from config import MAP_CENTER, MAP_ZOOM, RISK_COLORS
import pandas as pd

class MapVisualizer:
    def __init__(self):
        """Initialize the MapVisualizer."""
        self.map = folium.Map(
            location=MAP_CENTER,
            zoom_start=MAP_ZOOM,
            tiles='CartoDB positron'
        )
        
    def _create_popup_content(self, row):
        """
        Create HTML content for the popup.
        
        Args:
            row (pd.Series): Data for a single country
            
        Returns:
            str: HTML content for the popup
        """
        return f"""
            <div style='width: 200px'>
                <h4>{row['country']}</h4>
                <p><b>Total Cases:</b> {row['cases']:,.0f}</p>
                <p><b>Cases per 100k:</b> {row['cases_per_100k']:,.1f}</p>
                <p><b>Active Cases:</b> {row['active_cases']:,.0f}</p>
                <p><b>Deaths:</b> {row['deaths']:,.0f}</p>
                <p><b>Recovery Rate:</b> {row['recovery_rate']:.1f}%</p>
                <p><b>Risk Level:</b> {row['risk_level'].title()}</p>
            </div>
        """
    
    def _get_color(self, risk_level):
        """
        Get color based on risk level.
        
        Args:
            risk_level (str): Risk level
            
        Returns:
            str: Hex color code
        """
        return RISK_COLORS.get(risk_level, "#9800F6")  # Default to gray if unknown
    
    def create_map(self, data, map_type='choropleth'):
        """
        Create an interactive map with the COVID-19 data.
        
        Args:
            data (pd.DataFrame): Processed COVID-19 data
            map_type (str): Type of map to create ('markers' or 'heatmap')
            
        Returns:
            folium.Map: Interactive map
        """
        if map_type == 'markers':
            # Create a marker cluster
            marker_cluster = MarkerCluster().add_to(self.map)
            
            # Add markers for each country
            for _, row in data.iterrows():
                # Skip if coordinates are missing
                if pd.isna(row['countryInfo']['lat']) or pd.isna(row['countryInfo']['long']):
                    continue
                    
                # Create popup content
                popup_content = self._create_popup_content(row)
                
                # Create circle marker
                folium.CircleMarker(
                    location=[row['countryInfo']['lat'], row['countryInfo']['long']],
                    radius=10,
                    popup=folium.Popup(popup_content, max_width=300),
                    color=self._get_color(row['risk_level']),
                    fill=True,
                    fill_color=self._get_color(row['risk_level']),
                    fill_opacity=0.7,
                    tooltip=row['country']
                ).add_to(marker_cluster)
            
            # Add a legend
            legend_html = """
                <div style="
                    position: fixed; 
                    top: 50px; right: 50px; width: 150px; height: 120px; 
                    border:2px solid grey; z-index:9999; font-size:14px;
                    background-color:white;
                    padding: 10px;
                ">
                <p><strong>Risk Levels</strong></p>
                <p><span style="color: #00FF00;">■</span> Low</p>
                <p><span style="color: #FFFF00;">■</span> Medium</p>
                <p><span style="color: #FFA500;">■</span> High</p>
                <p><span style="color: #FF0000;">■</span> Very High</p>
                </div>
            """
            self.map.get_root().add_child(folium.Element(legend_html))
        
        elif map_type == 'heatmap':

            # marker_cluster = MarkerCluster().add_to(self.map)
            
            # # Add markers for each country
            # for _, row in data.iterrows():
            #     # Skip if coordinates are missing
            #     if pd.isna(row['countryInfo']['lat']) or pd.isna(row['countryInfo']['long']):
            #         continue
                    
            #     # Create popup content
            #     popup_content = self._create_popup_content(row)
                
            #     # Create circle marker
            #     folium.CircleMarker(
            #         location=[row['countryInfo']['lat'], row['countryInfo']['long']],
            #         radius=10,
            #         popup=folium.Popup(popup_content, max_width=300),
            #         color=self._get_color(row['risk_level']),
            #         fill=True,
            #         fill_color=self._get_color(row['risk_level']),
            #         fill_opacity=0.7,
            #         tooltip=row['country']
            #     ).add_to(marker_cluster)

            # Prepare heatmap data: [lat, lon, intensity]
            heat_data = [
                [row['countryInfo']['lat'], row['countryInfo']['long'], row['cases']]
                for _, row in data.iterrows()
                if not pd.isna(row['countryInfo']['lat']) and not pd.isna(row['countryInfo']['long'])
            ]

            print("Heatmap data sample:", heat_data[:5])

            # Add heatmap layer
            HeatMap(
                heat_data,
                min_opacity=0.4,
                max_opacity=0.8,
                radius=25,
                blur=15,
                gradient={0.1: 'blue', 0.3: 'lime', 0.5: 'yellow', 0.7: 'orange', 0.9: 'purple'}
            ).add_to(self.map)
        
        elif map_type == 'choropleth':
            # Requires a GeoJSON file with country boundaries and ISO3 codes as 'id'
            geojson_path = "world-countries.json"  # Make sure this file exists in your project directory
            value_col = "cases"  # or "cases_per_100k" if you want per capita
            legend_name = "Total Cases"

            m = folium.Map(location=MAP_CENTER, zoom_start=MAP_ZOOM, tiles='CartoDB positron')

            folium.Choropleth(
                geo_data=geojson_path,
                name='choropleth',
                data=data,
                columns=['country_code', value_col],
                key_on='feature.id',
                fill_color='PuBuGn',
                fill_opacity=0.7,
                line_opacity=0.2,
                legend_name=legend_name,
                nan_fill_color='white'
            ).add_to(self.map)

            # folium.LayerControl().add_to(m)
            # return m
        
        return self.map
    
    def save_map(self, filename='new_map.html'):
        """
        Save the map to an HTML file.
        
        Args:
            filename (str): Name of the output file
        """
        self.map.save(filename)