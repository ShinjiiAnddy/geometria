from .areas import area_rectangulo, area_circulo, area_triangulo
from .volumes import (
    volume_box as volumen_paralelepipedo,
    volume_cone as volumen_cono,
    volume_sphere as volumen_esfera,
    volume_cone as volumen_cilindro,
)

__all__ = [
    "area_rectangulo",
    "area_circulo",
    "area_triangulo",
    "volumen_paralelepipedo",
    "volumen_cono",
    "volumen_esfera",
    "volumen_cilindro",
]
