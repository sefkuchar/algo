import math

def factorization(n):
    numbers = {}

    while n % 2 == 0:
        numbers[2] = numbers.get(2, 0) + 1
        n //= 2

    for i in range(3,int(n**0.5)+1,2):
        while n % i== 0:
            numbers[i] = numbers.get(i, 0) + 1
            n //= i
    if n > 1:
        numbers[n] = numbers.get(n, 0) + 1
    return numbers

n = int(input())

numbers = factorization(n)

print(' * '.join(f'{p}^{c}' if c > 1 else f'{p}' for p, c in numbers.items()))
