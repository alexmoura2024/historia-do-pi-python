from fractions import Fraction
from math import pi

def sexagesimal(inteiro, *digitos):
    if type(inteiro) is not int or inteiro < 0:
        raise ValueError("Use inteiro nao negativo")
    if any(type(d) is not int or not 0 <= d < 60
           for d in digitos):
        raise ValueError("Digitos invalidos")
    return Fraction(inteiro) + sum(
        (Fraction(d, 60**k)
         for k, d in enumerate(digitos, 1)),
        Fraction(0))

coef_area = sexagesimal(0, 5)
coef_susa = sexagesimal(0, 57, 36)
q1 = 1 / (4 * coef_area)
q2 = 3 / coef_susa

assert q1 == 3
assert q2 == Fraction(25, 8)
assert 9 * coef_area == Fraction(3, 4)

for q in (q1, q2):
    erro_pi = 100 * (float(q)/pi - 1)
    erro_area = 100 * (pi/float(q) - 1)
    print(q, f"pi: {erro_pi:+.6f}%",
          f"area: {erro_area:+.6f}%")
