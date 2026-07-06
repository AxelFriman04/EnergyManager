"""
WeatherService
--------------
Author: Axel Friman

Purpose:
    WeatherService is responsible for retrieving weather-related data from
    external APIs and transforming it into simplified metrics
    used by the decision system.

    In this implementation, it focuses on solar radiation forecasting,
    which is used as a proxy for expected solar energy production.

Responsibilities:
    - Fetch hourly weather forecast data from external API
    - Extract shortwave radiation values
    - Aggregate radiation into daily totals
    - Provide convenience methods for today and specific days

Dependencies:
    - Open-Meteo API (or equivalent configured endpoint)
    - Environment variables:
        - LATITUDE
        - LONGITUDE
        - TIMEZONE
    - Utility function getToday()

Output:
    Returns aggregated solar radiation (not kWh, but summed W/m² proxy)
"""
import requests
import os

from src.energy_manager.utils.time import getToday


class WeatherService:
    def __init__(self, config):
        self.config = config

    def getTotalSolarRadiationToday(self) -> float:
        return self.getTotalSolarRadiationByDay(getToday())

    def getTotalSolarRadiationByDay(self, day: str) -> float:
        url = self.config["weatherData"]["api"]

        latitude = float(os.getenv("LATITUDE"))
        longitude = float(os.getenv("LONGITUDE"))
        timezone = os.getenv("TIMEZONE")

        params = {
            "latitude": latitude,
            "longitude": longitude,
            "hourly": "shortwave_radiation",
            "forecast_days": 7,
            "timezone": timezone
        }

        response = requests.get(url, params=params)
        data = response.json()

        radiation = data["hourly"]["shortwave_radiation"]
        times = data["hourly"]["time"]

        total = 0.0

        for t, r in zip(times, radiation):
            if t.startswith(day):
                total += r

        return total