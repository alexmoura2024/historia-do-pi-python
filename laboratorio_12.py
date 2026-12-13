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


def convergents(a):
    p0,p1,q0,q1 = 0,1,1,0
    out=[]
    for k,c in enumerate(a):
        if type(c) is not int or (k > 0 and c < 1):
            raise ValueError("Coeficiente invalido")
        p = c*p1 + p0
        q = c*q1 + q0
        if p*q1-p1*q != (-1 if k%2==0 else 1):
            raise ValueError("Determinante incorreto")
        out.append(F(p,q))
        p0, p1 = p1, p
        q0, q1 = q1, q
    return out

if __name__ == '__main__':
    l,u=machin(40)
    a=cf_interval(l,u,12)
    if len(a)!=12 or a[:6]!=[3,7,15,1,292,1]:
        raise ValueError("Certificado insuficiente")
    c=convergents(a)
    if c[:5]!=[F(3),F(22,7),F(333,106),F(355,113),F(103993,33102)]:
        raise ValueError("Convergentes inesperados")
    print('Indice   Coeficiente   Convergente   Cota aprox.')
    for k,v in enumerate(c[:-1]):
        err=max(abs(l-v),abs(u-v))
        if err >= F(1,a[k+1]*v.denominator**2):
            raise ValueError("Cota de erro nao certificada")
        print(k,a[k],v,float(err))
    print('Coeficientes:', a)
    print('Todos os testes passaram.')
