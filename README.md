# weather-cli

A lightweight Python command-line tool that shows the current weather and a 3-day forecast for any city. Poweredfree [Open-Meteo](https://open-meteo.com/) API.

## Example

```
> python weather.py Berlin
Berlin, Germany
Today: 7.4 °C, Raining, wind 12.1 km/h

Fri    Raining          0.1 to  4.5 °C
Sat    Snowing         -0.2 to  1.3 °C
Sun    Cloudy          -2.7 to -0.2 °C
```

## Features

- Look up any city by name
- Shows temperature, wind speed and a short description (sunny, cloudy, raining, ...)
- 3-day forecast with the low and high temperature for each day
- Uses the city's own time zone, so "tomorrow" is tomorrow where the city is
- Tells day from night, so a clear sky at night is "Clear night", not "Sunny"
- Defaults to Berlin when no city is given

## Installation

You need [Python 3](https://www.python.org/downloads/).

```
git clone https://github.com/sahyun-h/weather-cli.git
cd weather-cli
pip install -r requirements.txt
```

## Usage

```
python weather.py              # weather in Berlin
python weather.py Paris        # weather in Paris
```

If the city can't be found, the script says so and exits.

## How it works

1. The city name is sent to the [Open-Meteo geocoding API](https://open-meteo.com/en/docs/geocoding-api), which returns its latitude and longitude.
2. Those coordinates are sent to the [Open-Meteo forecast API](https://open-meteo.com/en/docs), which returns the current weather and the forecast for the next days.
3. The forecast API describes the sky as a number, a [WMO weather code](https://www.nodc.noaa.gov/archive/arc0021/0002199/1.1/data/0-data/HTML/WMO-CODE/WMO4677.HTM). The script turns that number into words like "Cloudy" or "Raining".


## Credits

Weather data by [Open-Meteo.com](https://open-meteo.com/), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
