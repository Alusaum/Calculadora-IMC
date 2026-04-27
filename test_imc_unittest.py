import unittest
from calculadora_IMC import classificar_imc

class TestCalculoIMC(unittest.TestCase):

    def test_magreza(self):
        self.assertEqual(classificar_imc(50.0, 1.70), "Magreza")

    def test_normal(self):
        self.assertEqual(classificar_imc(70.0, 1.75), "Normal")

    def test_sobrepeso(self):
        self.assertEqual(classificar_imc(85.0, 1.75), "Sobrepeso")

    def test_obesidade_grau_I(self):
        self.assertEqual(classificar_imc(100.0, 1.75), "Obesidade grau I")

    def test_obesidade_grau_II(self):
        self.assertEqual(classificar_imc(115.0, 1.75), "Obesidade grau II")

    def test_obesidade_grau_III(self):
        self.assertEqual(classificar_imc(130.0, 1.70), "Obesidade grau III")

    def test_altura_invalida(self):
        with self.assertRaises(ValueError):
            classificar_imc(70.0, 0)

if __name__ == '__main__':
    unittest.main()