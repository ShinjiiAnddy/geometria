from geometria import (
    area_rectangulo,
    area_circulo,
    area_triangulo,
    volumen_paralelepipedo,
    volumen_cono,
    volumen_esfera,
    volumen_cilindro,
)

def test_area_rectangulo():
    assert area_rectangulo(4, 5) == 20

def test_area_triangulo():
    assert area_triangulo(10, 6) == 30

def test_otras_figuras():
    assert area_circulo(3) > 0
    assert volumen_paralelepipedo(2, 3, 4) > 0
    assert volumen_cono(3, 5) > 0
    assert volumen_esfera(3) > 0
    assert volumen_cilindro(2, 5) is not None
