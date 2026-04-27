import pytest
from calculadora_IMC import classificar_imc

@pytest.mark.parametrize("peso, altura, resultado_esperado", [
    (50.0, 1.70, "Magreza"),           # IMC = 17.3
    (70.0, 1.75, "Normal"),            # IMC = 22.9
    (85.0, 1.75, "Sobrepeso"),         # IMC = 27.8
    (100.0, 1.75, "Obesidade grau I"), # IMC = 32.7
    (115.0, 1.75, "Obesidade grau II"),# IMC = 37.6
    (130.0, 1.70, "Obesidade grau III")# IMC = 45.0
])
def test_todas_classificacoes_imc(peso, altura, resultado_esperado):
    assert classificar_imc(peso, altura) == resultado_esperado

def test_altura_zero_deve_gerar_erro():

    with pytest.raises(ValueError):
        classificar_imc(70, 0)