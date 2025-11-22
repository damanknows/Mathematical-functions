import math

def order_mod(a, n):
   
    if n <= 1:
        raise ValueError("Modulus n must be greater than 1.")

    if math.gcd(a, n) != 1:
        raise ValueError(f"The order is undefined because {a} and {n} are not coprime (gcd(a, n) != 1).")

   
    k = 1
   
    current_power = a % n

   
    while current_power != 1:
       
        current_power = (current_power * a) % n
        k += 1

    return k


A = 3
N = 7
K = order_mod(A, N)


print(f"The order of {A} modulo {N} is k = {K}")
print(f"Check: {A}^{K} mod {N} = {pow(A, K, N)}")
