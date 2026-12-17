# Avance del Proyecto Integrador — Semana 3

## 1. Descripción del Módulo Desarrollado
En esta semana se estructuró el repositorio colaborativo y se desarrolló el módulo **Core**
(`src/core/calculator.py`), encargado de calcular la huella de carbono (`kg CO₂e`) a partir
del consumo eléctrico (`watts`) y el tiempo de uso (`hours`).

## 2. Principios SOLID y Clean Code Aplicados
- **Responsabilidad Única (SRP):** Separación entre cálculo (`calculator.py`), validación
  (`validators.py`), factores de emisión (`emission_factors.py`) y errores (`exceptions.py`).
- **Abierto/Cerrado (OCP) e Inversión de Dependencias (DIP):** El calculador depende de la
  abstracción `EmissionFactorProvider`, permitiendo cambiar el factor de emisión (por país o
  base de datos) sin modificar la lógica central.
- **Módulo Puro:** No utiliza interfaz gráfica ni conexión a base de datos real.

## 3. Controles de Seguridad Implementados
- Rechazo estricto de valores negativos, nulos, booleanos, `NaN` o infinitos.
- Control de rangos máximos físicos (`MAX_WATTS`, `MAX_HOURS`) para evitar valores incoherentes.
- Sanitización de etiquetas de texto mediante lista blanca regex (`SAFE_LABEL_REGEX`).
- Uso de `Decimal` para evitar errores de precisión de punto flotante en los cálculos.
