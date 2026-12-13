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
