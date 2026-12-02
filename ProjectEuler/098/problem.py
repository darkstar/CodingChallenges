from itertools import combinations,permutations
from math import isqrt

def is_anagram(w1, w2):
    if len(w1) != len(w2):
        return False

    for c in set(w1):
        if w1.count(c) != w2.count(c):
            return False
    return True

def is_square(n):
    a = isqrt(n)
    return a * a == n

with open("words.txt", mode="r") as f:
    allwords = [x.strip('"') for x in f.readline().split(",")]

words = {}
for w in allwords:
    if len(w)==1: # no anagrams for words of length 1
        continue
    if len(w) in words.keys():
        words[len(w)].append(w)
    else:
        words[len(w)] = [w]

anagrams = []
for k in words.keys():
    w = words[k]
    while len(w) > 1:
        w1 = w[0]
        ana = set([w1])
        for w2 in w[1:]:
            if is_anagram(w1, w2):
                ana.add(w2)
        w = list(set(w) - ana)
        if len(ana) > 1:
            anagrams.append(ana)

best = 0

for a in anagrams:
    a = list(a)
    for w1, w2 in combinations(a, 2):
        letters = list(set(w1))
        for digits in permutations("0123456789", len(letters)):
            # replace letters with digits
            w1r = w1
            w2r = w2

            for i in range(len(letters)):
                w1r = w1r.replace(letters[i], digits[i])
                w2r = w2r.replace(letters[i], digits[i])

            if w1r[0] == "0" or w2r[0] == "0":
                continue

            n1 = int(w1r)
            n2 = int(w2r)

            if is_square(n1) and is_square(n2):
                best = max(best, max(n1, n2))

print(best)
