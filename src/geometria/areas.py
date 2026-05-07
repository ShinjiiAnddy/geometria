"""Funciones para calcular áreas geométricas."""

import math


def area_rectangulo(longitud, ancho):
    """
    Calcula el área de un rectángulo.

    Parámetros:
        longitud (float): Longitud del rectángulo.
        ancho (float): Ancho del rectángulo.

    Retorna:
        float: Área del rectángulo.
    """
    return longitud * ancho


def area_circulo(radio):
    """
    Calcula el área de un círculo.

    Parámetros:
        radio (float): Radio del círculo.

    Retorna:
        float: Área del círculo.
    """
    return math.pi * radio ** 2


def area_triangulo(base, altura):
    """
    Calcula el área de un triángulo.

    Parámetros:
        base (float): Base del triángulo.
        altura (float): Altura del triángulo.

    Retorna:
        float: Área del triángulo.
    """
    return (base * altura) / 2