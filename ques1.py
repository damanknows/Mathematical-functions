def is_deficient(n):
    if n <= 1:
        return True  
    proper_divisor_sum = sum(i for i in range(1, n) if n % i == 0)
    return proper_divisor_sum < n
print(is_deficient(20))