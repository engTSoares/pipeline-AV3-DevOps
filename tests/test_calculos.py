import unittest

from calculos import calcular_consumo_agua, calcular_imc


class TestCalculos(unittest.TestCase):
    # ---------- casos comuns ----------
    def test_imc_peso_normal(self):
        self.assertAlmostEqual(calcular_imc(70, 1.75), 22.86, places=2)

    def test_imc_sobrepeso(self):
        self.assertAlmostEqual(calcular_imc(90, 1.80), 27.78, places=2)

    def test_agua_70kg(self):
        self.assertAlmostEqual(calcular_consumo_agua(70), 2.45, places=2)

    def test_agua_80kg(self):
        self.assertAlmostEqual(calcular_consumo_agua(80), 2.80, places=2)

    # ---------- casos especiais ----------
    def test_imc_altura_zero(self):
        with self.assertRaises(ValueError):
            calcular_imc(70, 0)

    def test_agua_peso_invalido(self):
        with self.assertRaises(ValueError):
            calcular_consumo_agua("abc")


if __name__ == "__main__":
    unittest.main()