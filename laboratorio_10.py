from fractions import Fraction as F
from math import comb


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


def machin(n, m=None):
    if m is None:
        m = n
    a,b = atan_interval(F(1,5), n)
    c,d = atan_interval(F(1,239), m)
    inferior = 16*a - 4*d
    superior = 16*b - 4*c
    return inferior, superior


def newton(n):
    if type(n) is not int or n < 1:
        raise ValueError("Numero de termos invalido")
    def t(k):
        return F(comb(2*k,k), (2*k+1)*2**(4*k+1))
    s = F(0)
    for k in range(n):
        s += 6*t(k)
    return s,s+8*t(n)


def decimal_cell(l,u,d):
    if type(l) not in (F, int) or type(u) not in (F, int):
        raise TypeError("Use extremos racionais exatos")
    l, u = F(l), F(u)
    if type(d) is not int or d<0:
        raise ValueError("Precisao decimal invalida")
    scale=10**d
    k=(l*scale+F(1,2))//1
    if not F(2*k-1,2*scale)<l<u<F(2*k+1,2*scale):
        raise ValueError("Intervalo cruza limite de arredondamento")
    return k

if __name__=='__main__':
    l,u=machin(80)
    k=decimal_cell(l,u,100)
    if decimal_cell(*machin(71,21),100) != k:
        raise ValueError("Valor arredondado inconsistente")
    digits=str(k)
    print('Pi, 100 casas:', digits[0]+'.'+digits[1:])
    print('Termos   Largura Machin   Largura Newton')
    for n in (1,2,5,10,20,40,80):
        a,b=machin(n)
        c,d=newton(n)
        if not (a<u and l<b and c<u and l<d):
            raise ValueError("Intervalos inconsistentes")
        print(n, float(b-a),float(d-c))
    if decimal_cell(*newton(40),16) != 31415926535897932:
        raise ValueError("Valor arredondado inesperado")
    print('Todos os testes passaram.')
