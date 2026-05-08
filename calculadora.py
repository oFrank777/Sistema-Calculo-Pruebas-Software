"""
Módulo de Lógica Matemática - Calculadora
Este módulo contiene las funciones aritméticas fundamentales con validaciones
técnicas y manejo de excepciones para entornos de ingeniería.
"""

def sumar(a: float, b: float) -> float:
    """
    Calcula la suma de dos números reales.
    
    Args:
        a (float): Primer operando.
        b (float): Segundo operando.
        
    Returns:
        float: Resultado de la adición.
    """
    return float(a + b)

def restar(a: float, b: float) -> float:
    """
    Calcula la diferencia entre dos números reales.
    
    Args:
        a (float): Minuendo.
        b (float): Sustraendo.
        
    Returns:
        float: Resultado de la sustracción.
    """
    return float(a - b)

def multiplicar(a: float, b: float) -> float:
    """
    Calcula el producto de dos números reales.
    
    Args:
        a (float): Primer factor.
        b (float): Segundo factor.
        
    Returns:
        float: Resultado de la multiplicación.
    """
    return float(a * b)

def dividir(a: float, b: float) -> float:
    """
    Calcula el cociente entre dos números reales.
    
    Args:
        a (float): Dividendo.
        b (float): Divisor.
        
    Returns:
        float: Resultado de la división.
        
    Raises:
        ValueError: Si el divisor es cero, cumpliendo con los requerimientos QA.
    """
    if b == 0:
        raise ValueError("No se puede dividir entre cero")
    return float(a / b)