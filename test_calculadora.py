import pytest
from calculadora import sumar, restar, multiplicar, dividir

"""
Módulo de Pruebas Unitarias - Auditoría Técnica QA
Este archivo contiene exactamente 14 casos de prueba validados bajo el patrón AAA.
"""

# --- TC-01 a TC-03: Sumas Parametrizadas ---
@pytest.mark.parametrize("id_test, a, b, esperado", [
    ("TC-01", 5, 3, 8),
    ("TC-02", -4, 4, 0),
    ("TC-03", 10.5, 2.5, 13)
])
def test_sumas_parametrizadas(id_test, a, b, esperado):
    # Arrange & Act
    resultado = sumar(a, b)
    # Assert
    assert resultado == esperado

# --- TC-04: Suma con número negativo (Test individual) ---
def test_suma_negativo_individual():
    # Arrange
    a, b = -4, 4
    esperado = 0
    # Act
    resultado = sumar(a, b)
    # Assert
    assert resultado == esperado

# --- TC-05 y TC-06: Restas Parametrizadas ---
@pytest.mark.parametrize("id_test, a, b, esperado", [
    ("TC-05", 10, 3, 7),
    ("TC-06", 3, 10, -7)
])
def test_restas_parametrizadas(id_test, a, b, esperado):
    # Arrange & Act
    resultado = restar(a, b)
    # Assert
    assert resultado == esperado

# --- TC-07 y TC-08: Multiplicaciones Parametrizadas ---
@pytest.mark.parametrize("id_test, a, b, esperado", [
    ("TC-07", 5, 0, 0),
    ("TC-08", 2.5, 4, 10.0)
])
def test_multiplicaciones_parametrizadas(id_test, a, b, esperado):
    # Arrange & Act
    resultado = multiplicar(a, b)
    # Assert
    assert resultado == esperado

# --- TC-09: División exacta ---
def test_division_exacta():
    # Arrange
    a, b = 10, 2
    esperado = 5.0
    # Act
    resultado = dividir(a, b)
    # Assert
    assert resultado == esperado

# --- TC-10: División por cero (Manejo de excepciones) ---
def test_division_por_cero_error():
    # Arrange
    a, b = 5, 0
    # Act & Assert
    with pytest.raises(ValueError, match="No se puede dividir entre cero"):
        dividir(a, b)

# --- TC-11: División con resultado decimal ---
def test_division_decimal():
    # Arrange
    a, b = 7, 2
    esperado = 3.5
    # Act
    resultado = dividir(a, b)
    # Assert
    assert resultado == esperado

# --- TC-12 a TC-14: Validación de tipos (Manejo de TypeError) ---
@pytest.mark.parametrize("id_test, a, b", [
    ("TC-12", "5", 3),
    ("TC-13", 10, [1, 2]),
    ("TC-14", None, 4)
])
def test_validacion_tipos_error(id_test, a, b):
    # Arrange & Act & Assert
    with pytest.raises(TypeError):
        sumar(a, b)

