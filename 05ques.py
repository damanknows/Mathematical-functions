def is_prime_internal(n):
    
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    # Check for factors up to sqrt(n)
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def is_fibonacci_number_internal(n):
   
    if n < 0:
        return False
        
    def is_perfect_square(k):
        if k < 0:
            return False
        # Calculate the integer square root
        s = int(k**0.5)
        return s * s == k

    # Check the two conditions for the Fibonacci property
    # 5*n^2 + 4 or 5*n^2 - 4 must be a perfect square.
    if is_perfect_square(5 * n * n + 4) or is_perfect_square(5 * n * n - 4):
        return True
    return False

def is_fibonacci_prime(n):
  
    if not is_prime_internal(n):
        return False
    
    if not is_fibonacci_number_internal(n):
        return False
        
    return True

# Single use case
TEST_NUMBER_1 = 13 
TEST_NUMBER_2 = 7  
TEST_NUMBER_3 = 8  
TEST_NUMBER_4 = 29  

print(f"{TEST_NUMBER_1} is Fibonacci and prime? {is_fibonacci_prime(TEST_NUMBER_1)}")
print(f"{TEST_NUMBER_2} is Fibonacci and prime? {is_fibonacci_prime(TEST_NUMBER_2)}")
print(f"{TEST_NUMBER_3} is Fibonacci and prime? {is_fibonacci_prime(TEST_NUMBER_3)}")
print(f"{TEST_NUMBER_4} is Fibonacci and prime? {is_fibonacci_prime(TEST_NUMBER_4)}")
