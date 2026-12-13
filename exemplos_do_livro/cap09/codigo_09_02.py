from laboratorio_08 import bounds, rounded_interval
n,L,U = bounds(2,61)
if n != 2**62:
    raise ValueError("Poligono inesperado")
k=rounded_interval(L,U,35)
if k != 314159265358979323846264338327950288:
    raise ValueError("Valor arredondado inesperado")
digitos = str(k)
print(digitos[0] + "." + digitos[1:])
