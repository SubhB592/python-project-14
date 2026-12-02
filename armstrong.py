def is_armstrong(n):
    power = len(str(n))
    total, temp = 0, n
    while temp > 0:
        digit = temp % 10
        total += digit ** power
        temp //= 10
    return total == n
