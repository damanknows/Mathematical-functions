def is_harshad(n):
    digit_sum = sum(int(d) for d in str(n))
    return n % digit_sum == 0
print(is_harshad(15))