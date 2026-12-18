import requests

params = {
    "latitude": 38.90,
    "longitude": -77.04,
    "current": "temperature_2m,wind_speed_10m",
    "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    "temperature_unit": "fahrenheit",
    "wind_speed_unit": "mph",
    "timezone": "America/New_York",
    "forecast_days": 3,
}

response = requests.get("https://api.open-meteo.com/v1/forecast", params=params)
response.raise_for_status()
data = response.json()
print("Current temperature:", data["current"]["temperature_2m"], "°F",)
