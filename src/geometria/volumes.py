"""Funciones para calcular volúmenes geométricos."""

import math


def volume_box(length, width, height):
    """
    Calcula el volumen de una caja rectangular.

    Parámetros:
        length (float): Longitud de la caja.
        width (float): Ancho de la caja.
        height (float): Altura de la caja.

    Retorna:
        float: Volumen de la caja.
    """
    return length * width * height


def volume_cone(radius, height):
    """
    Calcula el volumen de un cono.

    Parámetros:
        radius (float): Radio del cono.
        height (float): Altura del cono.

    Retorna:
        float: Volumen del cono.
    """
    return (math.pi * radius ** 2 * height) / 3


def volume_sphere(radius):
    """
    Calcula el volumen de una esfera.

    Parámetros:
        radius (float): Radio de la esfera.

    Retorna:
        float: Volumen de la esfera.
    """
    return (4 / 3) * math.pi * radius ** 3