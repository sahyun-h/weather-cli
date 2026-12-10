import requests
import sys
from datetime import date

city = " ".join(sys.argv[1:]) or "Berlin"  # Berlin by default

geo = requests.get(
    "https://geocoding-api.open-meteo.com/v1/search",
    params={"name": city, "count": 1},
).json()

if not geo.get("results"):
    print(f"City '{city}' not found.")
    sys.exit(1)

place = geo["results"][0]

data = requests.get(
    "https://api.open-meteo.com/v1/forecast",
    params={
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "current": "temperature_2m,weather_code,wind_speed_10m,is_day",
        "daily": "weather_code,temperature_2m_max,temperature_2m_min",
        "forecast_days": 4,
        "timezone": "auto",
    },
).json()
weather = data["current"]
daily = data["daily"]

def describe(weather_code, is_day):
    if weather_code == 0:
        return "Sunny" if is_day else "Clear night"
    if weather_code in (1, 2):
        return "Partly cloudy"
    if weather_code == 3:
        return "Cloudy"
    if weather_code in (45, 48):
        return "Foggy"
    if 51 <= weather_code <= 67 or 80 <= weather_code <= 82:
        return "Raining"
    if 71 <= weather_code <= 77 or weather_code in (85, 86):
        return "Snowing"
    if weather_code >= 95:
        return "Thunderstorm"
    return "Unknown"

# Current weather
sky_now = describe(weather["weather_code"], weather["is_day"])
print(f"{place['name']}, {place['country']}")
print(f"Currently: {weather['temperature_2m']} °C, {sky_now}, wind {weather['wind_speed_10m']} km/h")
print()

# 3-day forecast
for i in range(1, 4):
    day_name = date.fromisoformat(daily["time"][i]).strftime("%a")  # e.g. "Fri"
    sky = describe(daily["weather_code"][i], True)
    low = daily["temperature_2m_min"][i]
    high = daily["temperature_2m_max"][i]
    print(f"{day_name:<6} {sky:<14} {low:>5.1f} to {high:>4.1f} °C")