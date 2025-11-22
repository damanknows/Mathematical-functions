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

def crt(remainders, moduli):
    """Solves a system of congruences using the Chinese Remainder Theorem."""
    if len(remainders) != len(moduli):
        raise ValueError("Remainders and moduli lists must have the same length")

    # N is the product of all moduli
    N = 1
    for m in moduli:
        N *= m

    result = 0
    for r_i, m_i in zip(remainders, moduli):
        # n_i is the product of all moduli except m_i
        n_i = N // m_i

       
        try:
            x_i = mod_inverse(n_i, m_i)
        except ValueError as e:
            raise ValueError(f"Moduli are not pairwise coprime or modular inverse failed for {n_i} mod {m_i}: {e}")

        result += r_i * n_i * x_i

    return result % N

R = [2, 3, 2]
M = [3, 5, 7]
X = crt(R, M)

print(f"System of congruences: x ≡ {R[0]} mod {M[0]}, x ≡ {R[1]} mod {M[1]}, x ≡ {R[2]} mod {M[2]}")
print(f"The unique solution modulo {M[0] * M[1] * M[2]} is x = {X}")
print(f"Check: {X} mod 3 = {X % 3}, {X} mod 5 = {X % 5}, {X} mod 7 = {X % 7}")
