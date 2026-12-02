MODULUS = 10000000000

def modpow2(n):
    if n == 0:
        return 1
    if n % 2 == 1:
        return (2 * modpow2(n - 1)) % MODULUS
    x = modpow2(n // 2)
    return (x * x) % MODULUS

res = 28433 * modpow2(7830457) + 1
print(res % MODULUS)
