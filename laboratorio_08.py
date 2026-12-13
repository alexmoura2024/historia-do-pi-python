from fractions import Fraction as F
from math import isqrt

# All rounding is outward, with a rational denominator S.
S = 10**100

def root(x):
    if type(x) not in (F, int):
        raise TypeError("Use fracao exata")
    x = F(x)
    if x < 0 or type(S) is not int or S < 1:
        raise ValueError("Radicando ou escala invalida")
    inteiro = x.numerator * S**2 // x.denominator
    m = isqrt(inteiro)
    return F(m,S), F(m+1,S)

def bounds(n, steps):
    # cos(pi/3)=1/2, cos(pi/2)=0
    if type(n) is not int or n not in (2,3) or type(steps) is not int or steps < 1:
        raise ValueError("Poligono ou etapas invalidos")
    a = b = F(1, 2) if n == 3 else F(0)
    for _ in range(steps):
        a = root((1+a)/2)[0]
        b = root((1+b)/2)[1]
        n *= 2
    if not 0 < a <= b < 1:
        raise ValueError("Escala insuficiente")
    s,t = root(1-b*b)[0], root(1-a*a)[1]
    if not 0 < s <= t:
        raise ValueError("Escala insuficiente")
    return n, n*s, n*t/a

def rounded_interval(l,u,d,base=10):
    if type(l) not in (F, int) or type(u) not in (F, int):
        raise TypeError("Use exact rational endpoints")
    l, u = F(l), F(u)
    if type(d) is not int or d<0:
        raise ValueError("Precisao decimal invalida")
    if type(base) is not int or base < 2:
        raise ValueError("Base invalida")
    # nearest grid cell, no tie allowed
    scale = base**d
    k = (l*scale+F(1,2))//1
    if not F(2*k-1,2*scale)<l<u<F(2*k+1,2*scale):
        raise ValueError("Intervalo cruza limite de arredondamento")
    return k

def digits(x,b,n):
    if type(x) not in (F, int):
        raise TypeError("Use fracao exata")
    if x < 0 or type(b) is not int or b < 2 or type(n) is not int or n < 0:
        raise ValueError("Valor, base ou quantidade invalidos")
    x=F(x)
    k = x // 1
    x -= k
    a=[]
    for _ in range(n):
        x *= b
        q = x // 1
        a.append(q)
        x -= q
    return k,a

if __name__=='__main__':
    for steps in (12,20,28,29):
        n,l,u=bounds(3,steps)
        print(n, 'width',float(u-l))
    n,l,u=bounds(3,28)
    # Compare truncamento e arredondamento de 2*pi.
    print('2*pi truncation', (2*l*10**16)//1,(2*u*10**16)//1)
    assert rounded_interval(2*l,2*u,16)==62831853071795865
    print('2*pi certificado: 6.2831853071795865')
    k = rounded_interval(2*l,2*u,9,base=60)
    print("2*pi rounded base 60",digits(F(k,60**9),60,9))
    assert digits(F(k,60**9),60,9)==(6,[16,59,28,1,34,51,46,14,50])
    print('2*pi sexagesimal',digits(2*l,60,9),digits(2*u,60,9))
    n,l,u=bounds(3,29)
    print('pi rounded 16',rounded_interval(l,u,16))
    assert rounded_interval(l,u,16)==31415926535897932
    print('Todos os testes passaram.')
