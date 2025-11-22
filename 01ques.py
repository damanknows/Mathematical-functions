def mod_inverse(a, m):
    a = a % m
    m0 = m
    x = 0
    y = 1
    
    if m == 1:
        return 0

    while a > 1:
        q = m // a
        m, a = a, m % a
        x, y = y - q * x, x
    
    if a != 1:
        raise ValueError("Modular inverse does not exist (a and m are not coprime)")
        
    if y < 0:
        y += m0
        
    return y

# Single use case
A = 3
M = 11
X = mod_inverse(A, M)
print(f"The modular multiplicative inverse of {A} mod {M} is {X}")
print(f"Check: ({A} * {X}) mod {M} = {(A * X) % M}")
