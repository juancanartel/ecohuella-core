import math
import re
from decimal import Decimal, InvalidOperation
from .exceptions import CoreValidationError

# Límites físicos razonables para evitar desbordamientos o valores incoherentes
MAX_WATTS = Decimal("10000000")      # 10 MW
MAX_HOURS = Decimal("8784")          # Máximo de horas en un año bisiesto
SAFE_LABEL_REGEX = re.compile(r"^[A-Za-zÁÉÍÓÚáéíóúÑñ0-9\s\-_]{2,60}$")


def sanitize_positive_decimal(raw_value, field_name: str, max_value: Decimal) -> Decimal:
    """
    Sanitiza y valida que una entrada numérica sea un número finito,
    estrictamente mayor o igual a cero (y no booleano) dentro de un rango seguro.
    """
    if isinstance(raw_value, bool) or raw_value is None:
        raise CoreValidationError(f"El campo '{field_name}' no admite valores booleanos ni nulos.")

    # Si llega como texto, limpiar espacios antes de intentar conversión estricta
    if isinstance(raw_value, str):
        cleaned = raw_value.strip()
        if not cleaned or len(cleaned) > 20:
            raise CoreValidationError(f"El campo '{field_name}' tiene un formato o longitud inválida.")
        raw_value = cleaned

    if isinstance(raw_value, float) and (math.isnan(raw_value) or math.isinf(raw_value)):
        raise CoreValidationError(f"El campo '{field_name}' no puede ser NaN ni infinito.")

    try:
        value = Decimal(str(raw_value))
    except (InvalidOperation, ValueError, TypeError):
        raise CoreValidationError(f"El campo '{field_name}' debe ser un valor numérico válido.")

    if not value.is_finite():
        raise CoreValidationError(f"El campo '{field_name}' debe ser un número finito.")

    if value < Decimal("0"):
        raise CoreValidationError(f"El campo '{field_name}' no puede ser negativo ({value}).")

    if value > max_value:
        raise CoreValidationError(
            f"El campo '{field_name}' excede el límite máximo permitido ({max_value})."
        )

    return value


def sanitize_label(raw_label: str, field_name: str = "dispositivo") -> str:
    """
    Sanitiza etiquetas de texto permitiendo únicamente caracteres alfanuméricos
    seguros para prevenir inyecciones (XSS / SQLi / caracteres de control).
    """
    if not isinstance(raw_label, str):
        raise CoreValidationError(f"El campo '{field_name}' debe ser una cadena de texto.")

    cleaned = raw_label.strip()
    if not SAFE_LABEL_REGEX.match(cleaned):
        raise CoreValidationError(
            f"El campo '{field_name}' contiene caracteres no permitidos o longitud inválida (2-60)."
        )
    return cleaned
