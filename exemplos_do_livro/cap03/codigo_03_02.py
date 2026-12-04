def multiplicar(a, b):
    if not isinstance(a, int) or a < 0:
        raise ValueError("a deve ser inteiro >= 0")
    total = 0
    while a:
        if a % 2 == 1:
            total += b
        a //= 2
        b *= 2
    return total

assert multiplicar(13, 8) == 104
assert multiplicar(8, 8) == 64
assert multiplicar(0, 9) == 0
