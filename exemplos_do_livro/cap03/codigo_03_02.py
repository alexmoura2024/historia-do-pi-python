def multiplicar(a, b):
    if type(a) is not int or a < 0:
        raise ValueError("a deve ser inteiro >= 0")
    if type(b) is not int:
        raise ValueError("b deve ser inteiro")
    total = 0
    while a > 0:
        if a % 2 == 1:
            total += b
        a //= 2
        b *= 2
    return total

print("13 x 8 =", multiplicar(13, 8))
assert multiplicar(13, 8) == 104
assert multiplicar(8, 8) == 64
assert multiplicar(0, 9) == 0
