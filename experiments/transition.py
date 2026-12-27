'Exact symbolic transition identities and rational near-tie instances.'
from fractions import Fraction as F
from itertools import product
import sympy as S

s, a, r = S.symbols('s a r')
star = (1 - a) ** 2 / (2 - a)
assert S.factor(s / (1 - a) - (s + a) * (1 - a) - a * (2 - a) / (1 - a) * (s - star)) == 0
assert S.factor((s + a / 2) * (1 - a) / (1 - a / 2) ** 2 - (s + a) * (1 - a) - (1 - a) / (1 - a / 2) ** 2 * ((s - F(1, 2)) * a + (1 - s / 4) * a * a - a ** 3 / 4)) == 0
assert S.factor(s / (1 - r) - (s + r) * (1 - r) - r * (2 * s - 1 + (2 - s) * r - r * r) / (1 - r)) == 0


def gap(x, y):
    return min(1, (1 - x) * (1 - y), (1 - x - y) / (1 - y), (1 - x - y) / (1 - x))

half = F(1, 2)

N = J = 0
for i, j in product([4, 12, 40, 100, 400], [2, 5, 14, 80, 300, 800]):
    u = F(1, 2 ** i)
    eps = u * u
    d = F(1, 2 ** j)
    for sig in set([d, half - d, half, half + d, 1 - d]):
        g = max(0, 1 - 2 * sig)
        h = max(0, 2 * sig - 1)
        L = min(1 - sig, g + eps / (u + h))
        s = max(sig, half)
        R = min(1 - s, eps / (u + h))
        a = R / 16
        x = 1 - s - a
        D = (s + a / 2) * (1 - a) / (1 - a / 2) ** 2 - gap(x, a)
        assert 0 < D <= h * a / 2 + a * a <= eps and x > a
        lower = a / 4
        if g:
            a = g / 8
            st = (1 - a) ** 2 / (2 - a)
            s = st + min(eps / 8, a / 16)
            x = 1 - s - a
            assert sig < s < half and x > a
            assert gap(x, a) == (1 - x) * (1 - a)
            assert 0 < s / (1 - a) - gap(x, a) <= eps
            lower = max(lower, 2 * a * (1 - a))
            J += 1
        assert lower >= L / 70
        N += 1
print('3 symbolic identities,', N, 'joint cases,', J, 'strict switches, all passed')
