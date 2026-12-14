from math import pi, sin, cos, hypot, sqrt, isfinite

# Frequencies of a fixed string by centered finite differences.
def mode(n, m, L=1.0, c=1.0):
    if (type(n) is not int or type(m) is not int
            or not 1 <= m < n):
        raise ValueError("Require 1 <= m < n")
    if not all(isfinite(v) and v > 0 for v in (L,c)):
        raise ValueError("Positive finite L and c required")
    h = L/n
    return 2*c/h*sin(m*pi/(2*n))/(2*pi)

# Quadrature for the nonlinear pendulum, using a regular integral.
def pendulum(theta, n=4000, L=1.0, g=9.81):
    if type(n) is not int or n < 2 or n % 2:
        raise ValueError("Simpson requires positive even n")
    if not (isfinite(theta) and abs(theta) < pi):
        raise ValueError("Require abs(theta) < pi")
    if not all(isfinite(v) and v > 0 for v in (L,g)):
        raise ValueError("Positive finite L and g required")
    k = cos(theta/2)  # complementary modulus
    h = pi/(2*n)
    if abs(theta)>pi/2 and h>k/4:
        raise ValueError("Refine n or use AGM near pi")
    s = 1+1/k+sum((4 if j%2 else 2)
        /hypot(cos(j*h),k*sin(j*h)) for j in range(1,n))
    return 4*sqrt(L/g)*h*s/3

if __name__ == '__main__':
    print("N, frequencia (Hz), erro absoluto")
    for n in (10,20,40,80):
        f=mode(n,1)
        print(n, f, abs(f-.5))
    print("Graus, periodo (s), T/T0")
    T0=2*pi/sqrt(9.81)
    for deg in (5,30,60,90):
        T=pendulum(deg*pi/180)
        print(deg,T,T/T0)

