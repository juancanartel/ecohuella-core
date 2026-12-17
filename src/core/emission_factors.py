from abc import ABC, abstractmethod
from decimal import Decimal


class EmissionFactorProvider(ABC):
    """Interfaz abstracta para proveedores de factores de emisión (SOLID: DIP y OCP)."""

    @abstractmethod
    def get_factor_kg_per_kwh(self) -> Decimal:
        """Devuelve el factor de emisión en kg CO2e por kWh consumido."""
        raise NotImplementedError


class StaticGridEmissionFactor(EmissionFactorProvider):
    """Proveedor con factor referencial de red eléctrica (ej. kg CO2e/kWh configurable)."""

    def __init__(self, factor_kg_per_kwh: str = "0.233") -> None:
        self._factor = Decimal(factor_kg_per_kwh)

    def get_factor_kg_per_kwh(self) -> Decimal:
        return self._factor
