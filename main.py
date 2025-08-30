"""
Main application file for the COVID-19 visualization project.
"""

from data_collector import DataCollector
from data_processor import DataProcessor
from visualizer import MapVisualizer

def main():
    """Main function to run the COVID-19 visualization application."""
    print("Starting COVID-19 visualization application...")
    
    # Initialize components
    collector = DataCollector()
    processor = DataProcessor()
    visualizer = MapVisualizer()
    
    # Collect data
    print("Collecting COVID-19 data...")
    covid_data = collector.get_covid_data()
    print("COVID data sample:", covid_data.head())
    
    print("Collecting population data...")
    population_data = collector.get_population_data()
    print("Population data sample:", population_data.head())
    
    if covid_data.empty or population_data.empty:
        print("Error: Failed to collect required data")
        return
    
    # Process data
    print("Processing data...")
    processed_data = processor.process_data(covid_data, population_data)
    
    # Create visualization
    print("Creating map visualization...")
    map_obj = visualizer.create_map(processed_data)
    
    # Save the map
    print("Saving map to covid_map.html...")
    visualizer.save_map()
    
    print("Done! Open covid_map.html in your web browser to view the visualization.")

if __name__ == "__main__":
    main()