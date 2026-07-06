from dataclasses import dataclass


@dataclass
class PricePoint:
    hour: int
    price_sek_per_kwh: float