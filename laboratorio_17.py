from fractions import Fraction as F
from math import isqrt
from laboratorio_10 import machin

A,B,C=13591409,545140134,640320

def chudnovsky(n, digits):
    if (type(n) is not int or type(digits) is not int
            or n<1 or digits<1):
        raise ValueError("Invalid term count or precision")
    if not F(7776*(A+B),A*C**3)<F(1,10**10):
        raise ValueError("Invalid series ratio bound")
    t,s=F(A),F(0)
    for k in range(n):
        s+=t
        r=F(A+B*(k+1),A+B*k)
        for j in range(1,7):
            r*=6*k+j
        r/=((k+1)**3*(3*k+1)*(3*k+2)*(3*k+3)*C**3)
        t*=-r
    lo,hi=sorted((s,s+t))
    scale=10**(digits+20)
    z=isqrt(10005*scale**2)
    return F(426880*z,scale)/hi,F(426880*(z+1),scale)/lo

def prefix(lo,hi,digits):
    if type(lo) not in (F, int) or type(hi) not in (F, int):
        raise TypeError("Use exact rational endpoints")
    lo, hi = F(lo), F(hi)
    if type(digits) is not int or digits<0 or not 0<=lo<=hi:
        raise ValueError("Invalid interval or precision")
    p,q=(lo*10**digits)//1,(hi*10**digits)//1
    if p!=q:
        raise ValueError("Interval crosses decimal boundary")
    # Convert in small chunks, without changing Python limits.
    parts = []
    while p >= 10**9:
        p, rem = divmod(p, 10**9)
        parts.append(f"{rem:09d}")
    return (str(p)+"".join(reversed(parts))).zfill(digits+1)

def bbp(n,m=12):
    # n is zero-based; result is the next hexadecimal digit.
    if type(n) is not int or type(m) is not int or n<0 or m<1:
        raise ValueError("Invalid position or tail length")
    s=F(0)
    for j,a in ((1,4),(4,-2),(5,-1),(6,-1)):
        for k in range(n+1):
            d=8*k+j
            s+=a*F(pow(16,n-k,d),d)
        for k in range(n+1,n+m+1):
            s+=a*F(1,16**(k-n)*(8*k+j))
    e=F(8,15*16**m)
    lo,hi=(16*(s-e))//1,(16*(s+e))//1
    if lo!=hi:
        raise ValueError("Increase m")
    return lo%16

if __name__=='__main__':
    l,u=chudnovsky(75,1000)
    a,b=machin(750)
    p=prefix(l,u,1000)
    assert p==prefix(a,b,1000)
    print("1000 casas certificadas:")
    print(p[0]+"."+p[1:51]+"..."+p[-20:])
    for n in (0,1,2,3,10,100,500):
        d=bbp(n)
        v,w=(l*16**(n+1))//1,(u*16**(n+1))//1
        assert v==w and d==v%16
        print('hex position',n+1,format(d,'X'))
