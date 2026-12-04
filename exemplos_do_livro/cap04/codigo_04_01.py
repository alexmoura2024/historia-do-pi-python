p, q = 1, 1
for i in range(8):
    delta = p*p - 2*q*q
    assert delta == (-1)**(i+1)
    print(p, q, f"{p/q:.10f}", delta)
    p, q = p + 2*q, p + q
