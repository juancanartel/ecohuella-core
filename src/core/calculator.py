from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from .emission_factors import EmissionFactorProvider, StaticGridEmissionFactor
from .validators import (
    MAX_HOURS,
    MAX_WATTS,
    sanitize_label,
    sanitize_positive_decimal,
)


@dataclass(frozen=True)
class CarbonFootprintResult:
    device_name: str
    watts: Decimal
    hours: Decimal
    energy_kwh: Decimal
    emission_factor: Decimal
    co2_kg: Decimal


class CarbonFootprintCalculator:
    """
    Motor lógico puro para estimar la huella de carbono (kg CO2e)
    a partir del consumo eléctrico en Watts y las horas de operación.
    """

    def __init__(self, factor_provider: EmissionFactorProvider | None = None) -> None:
        self._factor_provider = factor_provider or StaticGridEmissionFactor()

    def calculate(self, watts, hours, device_name: str = "Equipo General") -> CarbonFootprintResult:
        safe_watts = sanitize_positive_decimal(watts, "watts", MAX_WATTS)
        safe_hours = sanitize_positive_decimal(hours, "hours", MAX_HOURS)
        safe_name = sanitize_label(device_name, "device_name")

        energy_kwh = (safe_watts * safe_hours) / Decimal("1000")
        factor = self._factor_provider.get_factor_kg_per_kwh()
        co2_kg = (energy_kwh * factor).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)

        return CarbonFootprintResult(
            device_name=safe_name,
            watts=safe_watts,
            hours=safe_hours,
            energy_kwh=energy_kwh.quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP),
            emission_factor=factor,
            co2_kg=co2_kg,
        )
