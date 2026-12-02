size = 50 

# scalar product of two vectors
def sprod(x1, y1, x2, y2):
    return x1*x2 + y1*y2

# check scalar product of all three difference vectors with (0, 0) as implied 3rd point
def anyorth(x1, y1, x2, y2):
    return sprod(x1, y1, x2, y1) * sprod(x1, y1, x2-x1, y2-y1) * sprod(x2, y2, x2-x1, y2-y1) == 0

result = 0

for p1 in range(1, (size + 1) * (size + 1) - 1):
    x1 = p1 % (size + 1)
    y1 = p1 // (size + 1)

    for p2 in range(p1 + 1, (size + 1) * (size + 1)):
        x2 = p2 % (size + 1)
        y2 = p2 // (size + 1)

        if anyorth(x1, y1, x2, y2):
            result += 1

print(result)
