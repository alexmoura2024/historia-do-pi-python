from fractions import Fraction as F
from laboratorio_10 import machin

def cf_interval(l, u, count):
    if type(l) not in (F, int) or type(u) not in (F, int):
        raise TypeError("Use extremos racionais exatos")
    l, u = F(l), F(u)
    if l > u or type(count) is not int or count < 1:
        raise ValueError("Intervalo ou quantidade invalida")
    out = []
    for _ in range(count):
        a = l // 1
        if a != u // 1:
            break
        out.append(a)
        if l == a:
            break
        novo_l = 1 / (u-a)
        novo_u = 1 / (l-a)
        l, u = novo_l, novo_u
    return out

l, u = machin(40)
a = cf_interval(l, u, 12)
print("Coeficientes certificados:", a)
if len(a) != 12 or a[:6] != [3, 7, 15, 1, 292, 1]:
    raise ValueError("Certificado insuficiente")
