def prime_factors(n):
    # Generate a list of primes up to sqrt(n) using the Sieve of Eratosthenes
    limit = int(n**0.5) + 1
    sieve = [True] * limit
    for x in range(2, int(limit**0.5) + 1):
        if sieve[x]:
            for i in range(x*x, limit, x):
                sieve[i] = False

    primes = [p for p in range(2, limit) if sieve[p]]

    # Factor n using the primes
    factors = []
    for p in primes:
        if p*p > n:
            break
        count = 0
        while n % p == 0:
            n //= p
            count += 1
        if count > 0:
            factors.append((p, count))

    # If n is a prime number greater than the square root of the original input,
    # it won't be included in the list of primes but should be included in the factors.
    if n > 1:
        factors.append((n, 1))

    return factors

# Test the function with an example
n = 600
factors = prime_factors(n)

# Print the prime factorization
print(' * '.join(f'{p}^{c}' for p, c in factors))