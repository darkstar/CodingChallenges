def xprod(x1, y1, x2, y2):
    return x1*y2-y1*x2

with open("input.txt", mode="r") as f:
    triangles = [ map(int, x.strip().split(",")) for x in f.readlines() ]

result = 0

# triangle format: x1, y1, x2, y2, x3, y3
# we assume no triangle has a side that goes *through* the origin
for x1, y1, x2, y2, x3, y3 in triangles:
    d1 = 1 if xprod(x2-x1, y2-y1, x2-0, y2-0) > 0 else -1
    d2 = 1 if xprod(x3-x2, y3-y2, x3-0, y3-0) > 0 else -1
    d3 = 1 if xprod(x1-x3, y1-y3, x1-0, y1-0) > 0 else -1

    if d1 == d2 and d2 == d3:
        result += 1

print(result)
