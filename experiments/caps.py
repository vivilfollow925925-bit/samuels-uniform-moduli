'Rational cap tests for products of two and three marginal laws.'
from fractions import Fraction as F
from itertools import product
from math import prod


def vertices(mu):
    for A in product([0, 1], repeat=len(mu)):
        z = [m * a for m, a in zip(mu, A)]
        D = 1 - sum(mu) + sum(z)
        yield prod((1 - v / D for v in z))



def stats(X):
    mu = [sum((x * p for x, p in Z)) for Z in X]
    rows = [(sum((x for x, p in r)), prod((p for x, p in r)), r) for r in product(*X) if sum((x for x, p in r)) < 1]
    p = sum((w for s, w, r in rows))
    e = sum((s * w for s, w, r in rows)) / p
    v = sum(((s - e) ** 2 * w for s, w, r in rows)) / p
    return (mu, p, e, v, rows)


N = 0
for n in (2, 3):
    laws = [[(F(0), 1 - p), (x, p)] for x in [F(1, 8), F(1, 2), F(3, 4), F(1)] for p in [F(1, 8), F(1, 2), F(3, 4)]]
    laws += [[(F(0), F(1, 2)), (F(1, 4), F(1, 4)), (F(3, 4), F(1, 4))], [(F(0), F(1))]]
    for X in product(laws, repeat=n):
        if sum((x * p for Z in X for x, p in Z)) >= 1:
            continue
        mu, p, e, v, rows = stats(X)
        delta = 1 - sum(mu)
        q = min(vertices(mu))
        assert p >= q
        for i in range(n):
            cov = sum(((s - e) * r[i][0] * w for s, w, r in rows)) / p
            drops = []
            for a, _ in X[i]:
                Y = list(X)
                Y[i] = [(min(x, a), w) for x, w in X[i]]
                m, b, f, _, _ = stats(Y)
                assert sum(mu) - e - sum(m) + f >= (1 - p / b) * (1 - e)
                if e > f:
                    assert p - q >= delta * (sum(mu) - e) * (e - f) / 4
                drops.append(e - f)
                N += 1
            assert max(drops) >= p * cov / 2
print('rational cap checks', N)
