# COVID-19 Case Intensity Visualization

This project visualizes COVID-19 case intensity on an interactive map using a red-to-green color gradient to represent high to low case counts. The data is normalized by population to show cases per 100k residents.

## Features

- Interactive map visualization using Folium
- Color-coded regions based on case intensity
- Clickable regions showing detailed statistics
- Population-normalized case counts
- Data from disease.sh API
- Optional ML forecasting (coming soon)

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python main.py
```

## Project Structure

- `data_collector.py`: Handles data fetching from COVID-19 APIs
- `data_processor.py`: Processes and normalizes the data
- `risk_scorer.py`: Calculates risk scores based on case counts
- `visualizer.py`: Creates the interactive map visualization
- `main.py`: Main application entry point
- `config.py`: Configuration settings and constants

## Data Sources

- COVID-19 data: disease.sh API
- Population data: World Bank API

## License

MIT License 