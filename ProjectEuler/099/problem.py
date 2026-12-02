import math

with open("input.txt", mode="r") as f:
    lines = [ x.split(",") for x in f.readlines() ]

best = 0
bestline = 0

for i in range(len(lines)):
    b = int(lines[i][0])
    e = int(lines[i][1])
    v = math.log2(b) * float(e)
    if v > best:
        best = v
        bestline = i + 1

print(bestline)
