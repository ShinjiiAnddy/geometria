from geometria.areas import (
    area_rectangulo,
    area_circulo,
    area_triangulo
)

from geometria.volumes import (
    volume_box,
    volume_cone,
    volume_sphere
)


print(area_rectangulo(5, 3))
print(area_circulo(2))
print(area_triangulo(4, 6))

print(volume_box(2, 3, 4))
print(volume_cone(2, 5))
print(volume_sphere(3))