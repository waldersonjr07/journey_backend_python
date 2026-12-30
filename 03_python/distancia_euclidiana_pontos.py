import math

def calcular_distancia(p1, p2):
    x1 = p1[0]
    y1 = p1[1]
    x2 = p2[0]
    y2 = p2[1]
    raiz = math.sqrt((x1 - x2)**2 + (y2 - y1)**2)
    return raiz

p1 = (0.0, 0.0)
p2 = (0.3, -0.4)

resultado = calcular_distancia(p1, p2)
print(resultado)