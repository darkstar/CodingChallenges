# For problem 100 I thought it would finally be time to learn 
# about Pell equations.
#
# We have the formula b/n * (b-1)/(n-1) = 1/2
#
# We multiply it out to get
#     2(b^2-b) - (n^2-n) = 0
# or
#     8(b^2-b) - 4(n^2-n) = 0
#
# Since (z^2-z) = (z - 1/2)^2 - 1/4  or (to remove fractions)
#      4(z^2-z) = (2z - 1)^2 - 1
# we can rewrite this equation as
#    2*[(2b - 1)^2 - 1] - [(2n - 1)^2 - 1] = 0
# we can substitute x=2n-1 and y=2b-1
# to get
#    2y^2 - x^2 = 1
# or
#   x^2 - 2y^2 = -1
# This is our Pell equation
#
# Rewrite it as
#   (x + y*sqrt(2)) (x - y*sqrt(2)) = -1
#
# To go on we need a first solution to it, which is easy to find:
# x0 = 1, y0 = 1
#
# The standard Pell recurrence formula can be found by inserting
# this known solution and separating for the unknown u,v in the
# following algebraic equation:
# (x0 + y0 * sqrt(2)) (x + y * sqrt(2))
# which gives
#   (1 + sqrt(2)) (x + y * sqrt(2))
# = x + 2*y + sqrt(2) * (x + y)
#   \-----/             \-----/
#    new x               new y
# so:
#   x' = x + 2y
#   y' = x + y
# But if we try that with (1, 1) (the known solution) we get (3, 2)
# but putting that into the Pell equation gives us 3^2 - 2*2^2 = 9 - 8 = 1
# and not -1. The next solution works though:
#   x' = 3 + 2*2 = 7
#   y' = 3 + 2 = 5
#  7^2 - 2*5^2 = 49 - 50 = -1
# So wither we only take every second solution, or we just derive the correct
# recurrence formula:
# (3 + 2*sqrt(2)) (x + y * sqrt(2))
# => 3x + 4y + sqrt(2) * (3y + 2x)
#    \-----/             \-------/
#     new x               new y
# So:
# x' = 3x + 4y
# y' = 2x + 3y
#
# Testing this with (1, 1) gives us (7, 5) immediately!
# The original values for b(blue discs) and n(total discs) are then
# b = (y+1)/2 and n=(x+1)/2

x, y = (1, 1)
while True:
    n = (x + 1) // 2
    b = (y + 1) // 2
    if n > 10**12:
        break
    x, y = 3 * x + 4 * y, 2 * x + 3 * y

print(b)
