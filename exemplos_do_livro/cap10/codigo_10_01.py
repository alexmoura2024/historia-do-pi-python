from fractions import Fraction as F

def atan_interval(x, n):
    if type(x) not in (F, int):
        raise TypeError("Use fracao exata")
    x = F(x)
    if not 0 < x <= 1 or type(n) is not int or n < 1:
        raise ValueError("Argumento ou numero de termos invalido")
    s = F(0)
    for k in range(n):
        termo = (-1)**k * x**(2*k+1) / (2*k+1)
        s += termo
    t = (-1)**n*x**(2*n+1)/(2*n+1)
    outra_soma = s + t
    return min(s, outra_soma), max(s, outra_soma)

def machin(n):
    a,b = atan_interval(F(1,5), n)
    c,d = atan_interval(F(1,239), n)
    inferior = 16*a - 4*d
    superior = 16*b - 4*c
    return inferior, superior

l,u = machin(80)
s = 10**100
k = (l*s+F(1,2))//1
if not F(2*k-1,2*s)<l<u<F(2*k+1,2*s):
    raise ValueError("Intervalo cruza limite de arredondamento")
digits = str(k)
print(digits[0]+'.'+digits[1:])
