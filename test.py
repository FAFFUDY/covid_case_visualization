import plotly.express as px
import pandas as pd

df = pd.DataFrame({
    "country_code": ["USA", "IND", "BRA", "RUS", "ZAF"],
    "risk_level": ["low", "medium", "high", "very_high", "extreme"],
    "country": ["United States", "India", "Brazil", "Russia", "South Africa"]
})

fig = px.choropleth(
    df,
    locations="country_code",
    color="risk_level",
    color_discrete_map={
        "low": "green",
        "medium": "yellow",
        "high": "orange",
        "very_high": "red",
        "extreme": "blue",
    },
    hover_name="country",
    projection="natural earth"
)
fig.write_html("plotly_test_map.html")