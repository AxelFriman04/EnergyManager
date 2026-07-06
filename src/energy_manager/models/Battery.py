
class Battery:
    def __init__(self, capacity_kwh: float, soc: float = 50.0):
        self.capacity_kwh = capacity_kwh  # total kapacitet
        self.soc = soc                    # state of charge i %

    def get_energy_kwh(self) -> float:
        """Hur mycket energi som finns i batteriet."""
        return (self.soc / 100) * self.capacity_kwh

    def charge(self, power_kw: float, hours: float = 1.0):
        """Laddar batteriet."""
        energy_added = power_kw * hours
        self._add_energy(energy_added)

    def discharge(self, power_kw: float, hours: float = 1.0):
        """Laddar ur batteriet."""
        energy_removed = power_kw * hours
        self._remove_energy(energy_removed)

    def _add_energy(self, energy_kwh: float):
        self.soc += (energy_kwh / self.capacity_kwh) * 100
        self.soc = min(self.soc, 100)

    def _remove_energy(self, energy_kwh: float):
        self.soc -= (energy_kwh / self.capacity_kwh) * 100
        self.soc = max(self.soc, 0)

    def __repr__(self):
        return f"Battery(soc={self.soc:.1f}%, capacity={self.capacity_kwh}kWh)"
