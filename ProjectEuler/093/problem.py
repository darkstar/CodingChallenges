import itertools as it
import operator as op
from fractions import Fraction

def safe_Fraction(a, b):
    try:
        return Fraction(a, b)
    except ZeroDivisionError:
        return None

ops = [ op.add, op.sub, op.mul, safe_Fraction ]

# evaulate all five possible trees with 4 given digits and 3 given ops
def evaluate(ds, ops):
    a, b, c, d = ds
    o1, o2, o3 = ops
    candidates = [ o3(o2(o1(a, b), c), d), # ((a * b) * c) * d
                   o3(o1(a, o2(b, c)), d), # ( a * (b * c)) * d
                   o2(o1(a, b), o3(c, d)), # (a * b) * (c * d)
                   o1(a, o2(b, o3(c, d))), # a * (b * ( c * d ))
                   o1(a, o3(o2(b, c), d))] # a * ((b * c) * d)
    return [ x for x in candidates if x is not None ]

def count(s):
    i = 1
    while True:
        if i not in s:
            return i - 1
        i = i + 1

best = 0
bestdigits = None

for digits in it.combinations([1, 2, 3, 4, 5, 6, 7, 8, 9], 4):
    nums = set()
    for p in it.permutations(digits):
        for o in it.product(ops, repeat=3):
            nums.update(evaluate(p, o))
    c = count(nums)
    if c > best:
        best = c
        bestdigits = digits

print("".join([str(x)  for x in bestdigits]))
