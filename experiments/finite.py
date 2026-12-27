"""Independent finite checks for the binomial examples and shared rounding.

A rational r within the range used in the proof is chosen before summation.
The strict inequality in the event is evaluated exactly by an integer cutoff.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt, prod

half = F(1, 2)


def strict_tail(k, r, t):
    """Pr(2r X/k < r-t) with X distributed as Binomial(k,1/2)."""
    cutoff = k*(r-t)/(2*r)
    largest = (cutoff.numerator-1)//cutoff.denominator
    return F(sum(comb(k, z) for z in range(largest+1)), 2**k)


def narrow():
    rows = nonempty = 0
    for j, s, k in product([2, 4, 7, 10], [F(1, 16), F(9, 20),
                             F(4999, 10000), half, F(501, 1000),
                             F(7, 8), 1-F(1, 2**80)], [1, 2, 24, 120, 512]):
        eps = F(1, 2**(2*j))
        t = eps/16
        if s < half:
            r0 = min((1-2*s)/8, s/8, F(1, 32))
        else:
            r0 = min(1-s, eps/(F(1, 2**j)+2*s-1))/16
        # 2j+3 is at least log(8/eps). Flooring keeps r below the paper's cap.
        r = min(r0, t * max(1, isqrt(k // (2*(2*j+3)))))
        m = 1-s-r
        assert 0 < m < 1-r+t and 3*r/k < s
        fail = strict_tail(k, r, t)
        if fail:
            nonempty += 1
        assert fail <= eps/8
        p = 1-m/(1-r+t)*(1-fail)
        q = s/(1-r) if s < half else (s+r)*(1-r/k)**k
        if k <= 24:
            # Equal small means allow exact enumeration by the number activated.
            def vertex(first, i):
                d = s+first*m+i*r/k
                return (1-first*m/d)*(1-r/(k*d))**i
            assert q == min(vertex(first, i) for first in (0, 1) for i in range(k+1))
        assert 0 <= p-q <= eps
        rows += 1
    assert nonempty
    print("Narrow marginals", rows, "positive strict binomial tails", nonempty)


def shared_uniform():
    count = 0
    for n in (2, 3, 4):
        means = [F(i, 2*n*(n+1)) for i in range(1, n+1)]
        slack = 1-sum(means)
        for ranks in product(range(5), repeat=n):
            z = [m*r/4 for m, r in zip(means, ranks)]
            total = sum(z)
            d = slack+total
            f = prod(1-x/d for x in z)
            second_distance = variance = 0
            feasible = False
            # One common uniform variable, with a partition of length 1/4.
            for k in range(1, 5):
                u = [m if k <= r else F(0) for m, r in zip(means, ranks)]
                du = slack+sum(u)
                second_distance += sum(abs(a-b) for a, b in zip(z, u))**2/4
                variance += (sum(u)-total)**2/4
                feasible |= prod(1-x/du for x in u) <= f
            assert second_distance <= 3*variance and feasible
            count += 1
    print("Common-uniform checks", count)


if __name__ == "__main__":
    narrow()
    shared_uniform()
