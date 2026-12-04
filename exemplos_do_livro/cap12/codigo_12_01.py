from fractions import Fraction as F
from laboratorio_10 import machin

def cf_interval(l, u, count):
    if type(l) not in (F, int) or type(u) not in (F, int):
        raise TypeError("Use exact rational endpoints")
    l, u = F(l), F(u)
    if l > u or type(count) is not int or count < 1:
        raise ValueError("Invalid interval or count")
    out = []
    for _ in range(count):
        a = l // 1
        if a != u // 1:
            break
        out.append(a)
        if l == a:
            break
        l, u = 1/(u-a), 1/(l-a)
    return out

l, u = machin(40)
a = cf_interval(l, u, 12)
print(a)
if len(a) != 12 or a[:6] != [3, 7, 15, 1, 292, 1]:
    raise ValueError("Insufficient certificate")
