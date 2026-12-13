from fractions import Fraction
from math import pi

estimativas = [Fraction(3), Fraction(25, 8),
               Fraction(256, 81), Fraction(22, 7),
               Fraction(355, 113)]

print("Fracao    Decimal       Erro abs.   Erro %")
for q in estimativas:
    valor = float(q)
    erro = abs(valor - pi)
    percentual = 100 * erro / pi
    print(f"{str(q):>7} {valor:.10f} "
          f"{erro:.3e} {percentual:.6f}%")

# Experimento 2: busca com denominador ate 100.
print("\nBusca racional:")
melhor_fracao = Fraction(3)
menor_erro = abs(float(melhor_fracao) - pi)

for b in range(1, 101):
    a = round(b * pi)
    q = Fraction(a, b)
    erro = abs(float(q) - pi)
    if erro < menor_erro:
        melhor_fracao = q
        menor_erro = erro

print("Melhor aproximacao:", melhor_fracao)
print("Erro absoluto:", f"{menor_erro:.6e}")
assert melhor_fracao == Fraction(311, 99)
assert Fraction(223, 71) < pi < Fraction(22, 7)

# Experimento 3: intervalo de medida (cm).
print("\nIntervalo de medida:")
C = Fraction("31.4")
d = Fraction("10.0")
tolerancia = Fraction("0.05")
inferior = (C - tolerancia) / (d + tolerancia)
superior = (C + tolerancia) / (d - tolerancia)
print("Limites exatos:", inferior, superior)
print(f"Limites decimais: {float(inferior):.6f}, "
      f"{float(superior):.6f}")
assert inferior <= superior
