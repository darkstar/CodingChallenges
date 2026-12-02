s1 = set([1])
s2 = set([89])

def next(n):
    res = 0
    while n > 0:
        d = n % 10
        n = n // 10
        res += d*d
    return res

def chain(n, stack=[]):
    if n in s1:
        s1.update(stack)
    elif n in s2:
        s2.update(stack)
    else:
        chain(next(n), stack + [n])

# brute force with memoization. Might take a while
for n in range(1, 10000000):
    chain(n)

print(len(s2))
