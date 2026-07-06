"""
DecisionEngine
--------------
Author: Axel Friman

Purpose:
    The DecisionEngine is responsible for deciding whether the battery
    should sell electricity or not. It combines multiple rules (SOC, price,
    and potentially weather or other signals) defined in the configuration file.

Responsibilities:
    - Evaluate State of Charge (SOC) constraints
    - Evaluate electricity price conditions
    - Combine multiple rules into a final SELL / DO NOT SELL decision

Configuration:
    Expected config structure:
    - battery.minSoc
    - sellRules: list of rules containing minSoc and minPrice

Example config:
    battery:
      minSoc: 20

    sellRules:
      - minSoc: 80
        minPrice: 1.5
"""

from src.energy_manager.models.Battery import Battery
from src.energy_manager.models.Price import PricePoint


class DecisionEngine:
    """
    Initializes the DecisionEngine with external configuration.

    Args:
        config (dict): System configuration loaded from config.yaml
    """
    def __init__(self, config):
        self.config = config

    """
    Checks whether the battery's State of Charge (SOC)
    is above the minimum threshold required for selling.

    Args:
        battery (Battery): Battery object containing current SOC

    Returns:
        bool: True if SOC is above the configured minimum, otherwise False
    """
    def socRule(self, battery: Battery) -> bool:
        return battery.soc > self.config["battery"]["minSoc"]

    """
    Evaluates whether the current electricity price satisfies
    any of the configured sell rules.

    Each rule defines:
        - minSoc: minimum battery level required for the rule
        - minPrice: minimum electricity price required for selling

    Logic:
        Returns True if at least one rule matches both SOC and price conditions.

    Args:
        battery (Battery): Current battery state
        price (PricePoint): Current electricity price

    Returns:
        bool: True if any rule is satisfied, otherwise False
    """
    def priceRule(self, battery: Battery, price: PricePoint) -> bool:
        for rule in self.config["sellRules"]:
            if (
                    battery.soc >= rule["minSoc"]
                    and price.price_sek_per_kwh >= rule["minPrice"]
            ):
                return True

        return False