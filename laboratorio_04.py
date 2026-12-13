from fractions import Fraction
from math import isqrt, pi, sin, sqrt

# Experimento 1: diagonal do quadrado.
p, q = 1, 1
referencia = sqrt(2)
print("p    q    p/q          delta   Erro abs.")
for i in range(8):
    delta = p*p - 2*q*q
    assert delta == (-1)**(i+1)
    assert isqrt(2*q*q)**2 != 2*q*q
    razao = p / q
    erro = abs(razao - referencia)
    print(p, q, f"{razao:.10f}", delta,
          f"{erro:.3e}")
    novo_p = p + 2*q
    novo_q = p + q
    p, q = novo_p, novo_q

# Experimento 2: quadratura da lunula.
print("\nLunula: a, coef. semicirculo, coef. setor, area")
for a in (1, 2, 5, Fraction(3, 2)):
    a = Fraction(a)
    semicirculo = a*a / 2
    setor = 2*a*a / 4
    assert semicirculo == setor
    area_lunula = a*a
    print(a, semicirculo, setor, area_lunula)

# Experimento 3: areas de poligonos inscritos.
print("\nLados    Area         Residuo")
anterior = 0
for n in (4, 8, 16, 32, 64, 128):
    area = n * sin(2*pi/n) / 2
    residuo = pi - area
    assert anterior < area < pi
    print(n, f"{area:.10f}", f"{residuo:.10f}")
    anterior = area
print("Todos os testes passaram.")
