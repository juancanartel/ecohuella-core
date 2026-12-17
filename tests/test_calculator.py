import unittest
from decimal import Decimal
from src.core.calculator import CarbonFootprintCalculator
from src.core.exceptions import CoreValidationError


class TestCarbonFootprintCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = CarbonFootprintCalculator()

    def test_calculo_valido_basico(self):
        result = self.calc.calculate(watts=1000, hours=2, device_name="Servidor Lab")
        self.assertEqual(result.energy_kwh, Decimal("2.0000"))
        self.assertEqual(result.co2_kg, Decimal("0.4660"))
        self.assertEqual(result.device_name, "Servidor Lab")

    def test_rechaza_watts_negativos(self):
        with self.assertRaises(CoreValidationError):
            self.calc.calculate(watts=-50, hours=3)

    def test_rechaza_horas_excesivas(self):
        with self.assertRaises(CoreValidationError):
            self.calc.calculate(watts=100, hours=10000)

    def test_rechaza_booleanos_y_nulos(self):
        with self.assertRaises(CoreValidationError):
            self.calc.calculate(watts=True, hours=1)
        with self.assertRaises(CoreValidationError):
            self.calc.calculate(watts=None, hours=1)

    def test_rechaza_inyeccion_en_nombre(self):
        with self.assertRaises(CoreValidationError):
            self.calc.calculate(watts=100, hours=1, device_name="<script>alert(1)</script>")


if __name__ == "__main__":
    unittest.main()
