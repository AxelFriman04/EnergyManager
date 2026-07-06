from dotenv import load_dotenv

from src.energy_manager.core.Controller import Controller
from src.energy_manager.core.DecisionEngine import DecisionEngine
from src.energy_manager.models.Battery import Battery
from src.energy_manager.models.Price import PricePoint
from src.energy_manager.models.WeatherData import WeatherData
from config.configLoader import ConfigLoader
from pathlib import Path
from dotenv import load_dotenv

import yaml

from src.energy_manager.services.WeatherService import WeatherService


def main():
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    CONFIG_PATH = BASE_DIR / "config" / "config.yaml"

    with open(CONFIG_PATH, "r") as file:
        config = yaml.safe_load(file)

    load_dotenv()

    b = Battery(15,100)
    prices = [
        PricePoint(0, 0.3),
        PricePoint(1, 0.25),
        PricePoint(2, 0.2),
        PricePoint(3, 0.2),
        PricePoint(4, 0.25),
        PricePoint(5, 0.4),
        PricePoint(6, 0.8),
        PricePoint(7, 1.2),
        PricePoint(8, 1.5),
        PricePoint(9, 1.8),
        PricePoint(10, 2.2),
        PricePoint(11, 2.5),
        PricePoint(12, 2.8),
        PricePoint(13, 3.0),
        PricePoint(14, 2.7),
        PricePoint(15, 2.3),
        PricePoint(16, 2.0),
        PricePoint(17, 1.8),
        PricePoint(18, 1.5),
        PricePoint(19, 1.2),
        PricePoint(20, 0.9),
        PricePoint(21, 0.6),
        PricePoint(22, 0.4),
        PricePoint(23, 0.3),
    ]

    d = DecisionEngine(config)
    print(d.shouldSell(b, prices[10]))
    w = WeatherService(config)
    solarRadiation = w.getDailySolarRadiation()
    print(f"Solinstrålning idag: {solarRadiation:.1f} W/m²")
    print(w.getTodaySolarRadiation())





if __name__ == "__main__":
    main()