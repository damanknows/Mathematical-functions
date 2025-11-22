def is_automorphic(n):
    square = n * n
    
    return str(square).endswith(str(n))
print(is_automorphic(5))
