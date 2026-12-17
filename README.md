# EcoHuella Core — Calculadora de Huella de Carbono

Motor lógico puro desarrollado en **Python 3.11+** como parte del Proyecto Integrador
(Semana 3) de la Carrera de Sistemas de Información y Ciberseguridad — ISTE.

## Objetivo
Calcular las emisiones de dióxido de carbono equivalente (kg CO₂e) a partir del consumo
eléctrico (Watts y horas de uso), aplicando principios **SOLID**, **Clean Code** y
**sanitización estricta de entradas** para evitar datos negativos, incoherentes o inyecciones.

## Estructura del Proyecto
- `src/core/`: Lógica de negocio pura (sin interfaz gráfica ni conexión a base de datos).
- `tests/`: Pruebas unitarias automatizadas con `unittest`.
- `docs/`: Documentación técnica y capturas de avance.
- `database/`: Reservado para integración futura con base de datos.

## Requisitos e Instalación
1. Clonar el repositorio:
   ```bash
   git clone [https://github.com/juancanartel/ecohuella-core.git](https://github.com/juancanartel/ecohuella-core.git)
   cd ecohuella-core
2. Crear y activar entorno virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate   # En Windows: venv\Scripts\activate
   ```
3. Ejecutar pruebas unitarias:
   ```bash
   python -m unittest discover -s tests -v
   ```
