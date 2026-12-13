"""Check cyclotomic and elementary hypotheses using only integer arithmetic."""
from math import isqrt, lcm


def prime(n):
    return n >= 2 and all(n % a for a in range(2, isqrt(n) + 1))


def order(a, l):
    y = a % l
    for i in range(1, l):
        if y == 1:
            return i
        y = y * a % l
    raise ValueError("nonunit")


def trim(f):
    while f and f[-1] == 0:
        f.pop()
    return f


def coprime(f, g, p):
    f = trim([x % p for x in f])
    g = trim([x % p for x in g])
    while g:
        inverse = pow(g[-1], -1, p)
        while len(f) >= len(g):
            u = f[-1] * inverse % p
            offset = len(f) - len(g)
            for j, v in enumerate(g):
                f[offset + j] = (f[offset + j] - u * v) % p
            trim(f)
        f, g = g, f
    return len(f) == 1


def class_test(p, q):
    d = (q - 1) // 2
    g = next(a for a in range(2, q) if order(a, q) == q - 1)
    b = [pow(g, i, q) for i in range(q - 1)]
    odd = [1] + [0] * (d - 1) + [1]
    even = [1] * d
    if not coprime(b, odd, p):
        return False
    for s in range(1, p - 1):
        power = [pow(r, p * s, p * p) for r in range(p)]
        if s % 2 == 1 and s != p - 2:
            if sum(r * power[r] for r in range(p)) % (p * p) == 0:
                return False
        table = [sum(j * power[(a + j * q) % p] for j in range(p))
                 for a in range(p)]
        values = [table[x % p] - table[1] for x in b]
        assert all(v % p == 0 for v in values)
        if not coprime([v // p for v in values], even if s % 2 else odd, p):
            return False
    return True


def qualifies(p, q):
    return (order(q, p) == p - 1 and lcm(2, order(p, q)) == q - 1
            and pow(q, p - 1, p * p) != 1 and pow(2, p - 1, p * p) != 1
            and class_test(p, q))


if __name__ == "__main__":
    primes = [n for n in range(5, 601) if prime(n)]
    count = 0
    for p in primes:
        if p > 31:
            break
        row = [q for q in primes if q > p and qualifies(p, q)]
        print(p, len(row), *row, flush=True)
        count += len(row)
    print("Total", count)
