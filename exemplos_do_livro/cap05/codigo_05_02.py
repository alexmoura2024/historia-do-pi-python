from math import pi, sin, tan

for n in [6, 12, 24, 48, 96, 192, 384]:
    lower = n*sin(pi/n)
    upper = n*tan(pi/n)
    print(n, f"{lower:.10f}",
          f"{upper:.10f}", f"{upper-lower:.10f}")
