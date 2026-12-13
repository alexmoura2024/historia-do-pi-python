from math import sqrt

p, q = 1, 1
referencia = sqrt(2)
print("p    q    p/q          delta   Erro abs.")
for i in range(8):
    delta = p*p - 2*q*q
    assert delta == (-1)**(i+1)
    razao = p / q
    erro = abs(razao - referencia)
    print(p, q, f"{razao:.10f}", delta,
          f"{erro:.3e}")
    novo_p = p + 2*q
    novo_q = p + q
    p, q = novo_p, novo_q
