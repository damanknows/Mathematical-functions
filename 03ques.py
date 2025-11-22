def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def is_quadratic_residue(a, p):
    a = a % p
    
    if not is_prime(p):
        raise ValueError("Modulus p must be a prime number.")

    if a == 0:
        return True

    if p == 2:
        return True

   
    exponent = (p - 1) // 2
    result = pow(a, exponent, p)
    
   
    return result == 1


A_RESIDUE = 9
P_PRIME = 17
A_NON_RESIDUE = 3

print(f"Is {A_RESIDUE} a quadratic residue mod {P_PRIME}? {is_quadratic_residue(A_RESIDUE, P_PRIME)}")
print(f"Is {A_NON_RESIDUE} a quadratic residue mod {P_PRIME}? {is_quadratic_residue(A_NON_RESIDUE, P_PRIME)}")
