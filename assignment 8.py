import random
import time

def is_prime_miller_rabin(n, k=20):
   
    
    if n < 2:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0:
        return False
    

   
    s = 0
    d = n - 1
    while d % 2 == 0:
        d //= 2
        s += 1
    

 
    for _ in range(k):
        a = random.randint(2, n - 2)
        x = pow(a, d, n)
        
        
        if x == 1 or x == n - 1:
            continue

       
        for _ in range(s - 1):
            x = (x * x) % n
            if x == 1:
                return False
            
            if x == n - 1:
                break
        else:
            return False
        
            
    return True


st=time.perf_counter()
number1 = 17
result1 = is_prime_miller_rabin(number1)
print(result1)

number2 = 561 
result2 = is_prime_miller_rabin(number2, k=10)
print(result2)
et=time.perf_counter()
duration=et-st
print(f"duration:{duration:.6f}")


