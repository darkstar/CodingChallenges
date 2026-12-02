from math import isqrt

def perfect_square(n):
    s = isqrt(n)
    return s * s == n

def has_int_area(a, delta):
    k = (3 * a + delta) * (a - delta)
    return perfect_square(k) and ( (a + delta) * (a + delta) * k ) % 16 == 0

result = 0

for a in range(2, 333333333 + 1):
    if (has_int_area(a, -1)):
        result += a + a + (a - 1)
    if (has_int_area(a, +1)):
        result += a + a + (a + 1)

print(result)
