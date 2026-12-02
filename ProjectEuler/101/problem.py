from fractions import Fraction

seq = list(map(lambda n: 1-n+n**2-n**3+n**4-n**5+n**6-n**7+n**8-n**9+n**10, range(1, 12)))

# Lagrange interpolation through a list of given points
# x coordinates are implied to be 1, 2, 3... (i.e. list index + 1)
def FIT(seq, n, x):
    s = 0
    for i in range(1, n+1):
        p = 1
        for j in range(1, n+1):
            if j == i:
                continue
            p *= Fraction(x - j, i - j)
        s += seq[i-1] * p
    return s

BOP = 0
for x in range(len(seq)):
    BOP += FIT(seq, x, x + 1)

print(BOP)
