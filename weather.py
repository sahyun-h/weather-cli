import requests
import sys

city = " ".join(sys.argv[1:]) or "Berlin"  # Berlin by default

geo = requests.get(
    "https://geocoding-api.open-meteo.com/v1/search",
    params={"name": city, "count": 1},
).json()

if not geo.get("results"):
    print(f"City '{city}' not found.")
    sys.exit(1)

place = geo["results"][0]

weather = requests.get(
    "https://api.open-meteo.com/v1/forecast",
    params={
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "current": "temperature_2m,weather_code,wind_speed_10m,is_day"
    },
).json()["current"]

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

print(f"{place['name']}, {place['country']}")
print(f"Temperature: {weather['temperature_2m']} °C")
print(describe(weather["weather_code"], weather["is_day"]))
print(f"Wind: {weather['wind_speed_10m']} km/h")
