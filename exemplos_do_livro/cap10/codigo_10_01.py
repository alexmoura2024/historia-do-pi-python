from fractions import Fraction as F

def atan_interval(x, n):
    if type(x) not in (F, int):
        raise TypeError("Use exact rational input")
    x = F(x)
    if not 0 < x <= 1 or type(n) is not int or n < 1:
        raise ValueError("Invalid argument or term count")
    s = sum(((-1)**k*x**(2*k+1)/(2*k+1)
             for k in range(n)), F(0))
    t = (-1)**n*x**(2*n+1)/(2*n+1)
    return min(s,s+t), max(s,s+t)

def machin(n):
    a,b = atan_interval(F(1,5), n)
    c,d = atan_interval(F(1,239), n)
    return 16*a-4*d, 16*b-4*c

l,u = machin(80)
s = 10**100
k = (l*s+F(1,2))//1
if not F(2*k-1,2*s)<l<u<F(2*k+1,2*s):
    raise ValueError("Interval crosses rounding boundary")
digits = str(k)
print(digits[0]+'.'+digits[1:])
