import math
from functools import lru_cache

done = set()
bestlen = 0
best = None

def divisors(num):
    d = []
    for i in range(1, math.isqrt(num) + 1):
        if num % i == 0:       # If 'i' is a divisor of 'num'
            d.append(i)        # Add 'i' to the list of divisors
            if i > 1 and i != num // i:
                d.append(num // i)  # Add the corresponding divisor
    return d

@lru_cache(maxsize=1000000)
def next(n):
    return sum(divisors(n))

def chain(ch):
    x = next(ch[-1])
    if x == 1:       # prime number
        return None
    if x > 1000000:  # we do not care about this chain
        return None
    if x == ch[0]:
        return ch
    if x in ch:
        return None
    ch.append(x)
    return chain(ch)

n = 2
while True:
    c = chain([n])
    if c is not None:
        if len(c) > bestlen:
            bestlen = len(c)
            best = c
    n = n + 1
    if n > 1000000:
        break

print(min(best))
