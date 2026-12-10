import pytest
from Sesion4.unitarias.src.ejercicios import Calculadora

@pytest.fixture
def calc():
    return Calculadora()

def test_sumar(calc):
    assert calc.sumar(3,5) == 8