# Three stability moduli for Samuels' inequality

[Preprint (PDF)](paper/moduli.pdf) · [中文说明](README.zh.md) · [LaTeX source](paper/main.tex) · [Verification record](verification.json)

A nearly optimal probability can correspond to a product distribution far from **every exact optimizer**, even with two independent variables. Which forms of approximation survive in high dimension?

## What varies

We consider $n\ge2$ independent nonnegative variables. At threshold one let $p=\Pr(\sum_i X_i<1)$, $\mu_i=\mathbb E X_i$, and $\delta=1-\sum_i\mu_i\ge\sigma>0$. Each comparison keeps the means. Write $q_*$ for the least possible failure probability with these means. We vary the means and the product subject to $p-q_*\le\varepsilon$. The distance is the sum of marginal Wasserstein distances of order one.

For $0\le z_i\le\mu_i$, a template has independent coordinates $\mu_i-z_i+D_z B_i$, with $D_z=\delta+\sum_i z_i$ and $B_i$ Bernoulli of parameter $z_i/D_z$. We compare three targets. The displayed moduli are the worst distances to the nearest target.

| Modulus | Target family |
| --- | --- |
| $\mathcal C_n$ | Any such template |
| $\mathcal V_n$ | A vertex, meaning each $z_i$ is zero or $\mu_i$ |
| $\mathcal E_n$ | Only vertices attaining $q_*$ |

## Joint transition

Define

$$a=\varepsilon\max\{1,\sqrt{n/\log(1/\varepsilon)}\},\qquad L=\min\left\{1-\sigma,(1-2\sigma)_++\frac{\varepsilon}{\sqrt\varepsilon+(2\sigma-1)_+}\right\}.$$

For any fixed $\sigma_0>0$, uniformly over $\sigma_0\le\sigma<1$, all $n\ge2$ and sufficiently small positive $\varepsilon$, the results are

$$\mathcal C_n\asymp\min(a,L),\qquad \mathcal V_n\asymp\min(a+\sqrt\varepsilon,L),\qquad \mathcal E_n\asymp L.$$

The constants for the first two depend only on $\sigma_0$. Their orders persist if the target must achieve probability at most $p$. For the exact target we prove $L/70\le\mathcal E_n\le56L$ for **all** $0<\sigma<1$ and $0<\varepsilon\le1/16$. The argument does not optimize the numerical factors.

At a fixed slack floor below $1/2$, the first two moduli can approach zero in a fixed dimension while the third stays bounded away from zero for positive deficits. Exactly at zero deficit all three distances vanish. The worst case ranges over mean vectors, so this does not contradict stability at fixed positive means.

## Evidence and reproduction

The [proof](paper/main.tex) builds on [Ling's inequality](https://arxiv.org/abs/2608.18392v2) and the [Han–Nie refinement](https://arxiv.org/abs/2608.22816v2). It uses conditional variances, a one-sided tail estimate and rounding with a shared uniform variable. See also the [paper on sharp constants at fixed means](https://github.com/vivilfollow925925-bit/samuels-stability).

```sh
python -m pip install -r requirements.txt
python check.py
```

Use Python 3.10 or newer. The checks cover 12,618 cap moves, three symbolic identities, 140 joint parameter cases including 55 strict switches, 140 binomial examples and 775 rounding checks. They record exact rational or symbolic comparisons. Typeset with two passes of `pdflatex main.tex` from [paper](paper/).

This AI-assisted preprint has undergone internal mathematical checks. Finite tests do not establish a general theorem. There has been no external peer review, full formal verification or determination of priority. [Research index](https://github.com/vivilfollow925925-bit/eureka-research)
