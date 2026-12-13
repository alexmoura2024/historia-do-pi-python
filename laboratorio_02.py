from fractions import Fraction
from math import pi

def sexagesimal(inteiro, *digitos):
    if type(inteiro) is not int or inteiro < 0:
        raise ValueError("Use inteiro nao negativo")
    valor = Fraction(inteiro)
    for k, d in enumerate(digitos, 1):
        if type(d) is not int or not 0 <= d < 60:
            raise ValueError("Digito invalido")
        valor += Fraction(d, 60**k)
    return valor

coef_area = sexagesimal(0, 5)
coef_susa = sexagesimal(0, 57, 36)
q1 = 1 / (4 * coef_area)
q2 = 3 / coef_susa
assert q1 == 3
assert q2 == Fraction(25, 8)
assert 9 * coef_area == Fraction(3, 4)

print("Fracao    Erro pi (%)   Erro area (%)")
for q in (q1, q2):
    valor = float(q)
    erro_pi = 100 * (valor / pi - 1)
    erro_area = 100 * (pi / valor - 1)
    print(f"{str(q):>6} {erro_pi:+12.6f} "
          f"{erro_area:+14.6f}")

# Experimento 2: conversao inversa por restos.
def para_sexagesimal(q):
    if type(q) not in (Fraction, int):
        raise TypeError("Use fracao exata")
    q = Fraction(q)
    if q < 0:
        raise ValueError("Use fracao nao negativa")
    inteiro, resto = divmod(q.numerator, q.denominator)
    digitos = []
    vistos = {}
    while resto != 0 and resto not in vistos:
        vistos[resto] = len(digitos)
        d, resto = divmod(60 * resto, q.denominator)
        digitos.append(d)
    if resto == 0:
        i = len(digitos)
    else:
        i = vistos[resto]
    return inteiro, tuple(digitos[:i]), tuple(digitos[i:])

assert sexagesimal(1, 12, 30) == Fraction(29, 24)
assert sexagesimal(0, 4, 48) == Fraction(2, 25)
assert para_sexagesimal(Fraction(1, 7)) == (0, (), (8, 34, 17))
assert para_sexagesimal(Fraction(1, 12)) == (0, (5,), ())
assert para_sexagesimal(q2) == (3, (7, 30), ())
print("\nInteiro, parte finita, periodo:")
for q in (Fraction(1, 7), Fraction(1, 12), q2):
    print(q, para_sexagesimal(q))

# Experimento 3: areas com comprimento fixo.
assert 900 / (4 * q1) == 75
assert 900 / (4 * q2) == 72
print("\nComprimento, areas estimadas, area de referencia:")
for C in (30, 18, 3):
    A1 = C**2 / (4 * q1)
    A2 = C**2 / (4 * q2)
    referencia = C**2 / (4 * pi)
    print(C, A1, A2, f"{referencia:.6f}")
print("Todos os testes passaram.")
