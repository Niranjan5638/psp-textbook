#!/usr/bin/env python3
"""Independent numerical verification of worked answers quoted in the textbook.

Every check recomputes a number that appears in the text (or in a quiz answer)
from first principles, so that a typo in an example is caught by the build
rather than by a reader. No third-party libraries are used: everything is
computed with the standard library, so the script runs anywhere.

Usage: python3 tools/verify_numbers.py
"""
from __future__ import annotations

import math
from math import comb, exp, factorial, log, pi, sqrt

FAILS: list[str] = []
CHECKS = 0


def check(label: str, computed: float, quoted: float, tol: float = 5e-3) -> None:
    global CHECKS
    CHECKS += 1
    if abs(computed - quoted) > tol * max(1.0, abs(quoted)):
        FAILS.append(f"{label}: computed {computed:.6g}, quoted {quoted:.6g}")


def binom_pmf(k: int, n: int, p: float) -> float:
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def poisson_pmf(k: int, lam: float) -> float:
    return exp(-lam) * lam**k / factorial(k)


def normal_cdf(x: float) -> float:
    return 0.5 * (1 + math.erf(x / sqrt(2)))


def gamma_cdf(x: float, shape: int, rate: float) -> float:
    """Erlang CDF, exact for integer shape."""
    return 1 - exp(-rate * x) * sum((rate * x) ** j / factorial(j) for j in range(shape))


# ---------------------------------------------------------------- Module 1
check("M1 poker: exactly two aces", comb(4, 2) * comb(48, 3) / comb(52, 5), 0.0399)
check("M1 birthday: n=23 shared", 1 - math.prod(1 - j / 365 for j in range(23)), 0.5073, 1e-3)
check("M1 derangements n=4", sum((-1) ** j / factorial(j) for j in range(5)), 0.375)
check("M1 Bayes diagnostic posterior", (0.99 * 0.01) / (0.99 * 0.01 + 0.05 * 0.99), 0.1667, 1e-3)
check("M1 Bayes with 10% prevalence", (0.99 * 0.10) / (0.99 * 0.10 + 0.05 * 0.90), 0.6875, 1e-3)
check("M1 occupancy n=6,r=10 all boxes used",
      sum((-1) ** j * comb(6, j) * (1 - j / 6) ** 10 for j in range(7)), 0.2718, 1e-3)
check("M1 urn two red without replacement", 5 / 8 * 4 / 7, 5 / 14, 1e-9)
check("M1 gambler's ruin i=5,N=10,p=0.45",
      (1 - (0.55 / 0.45) ** 5) / (1 - (0.55 / 0.45) ** 10), 0.270, 5e-3)
check("M1 geometric tail P(N>=2) for p=2/3", (1 / 3) ** 1, 1 / 3, 1e-9)

# ---------------------------------------------------------------- Module 2
check("M2 Bin(10,0.2) P(X=3)", binom_pmf(3, 10, 0.2), 0.2013, 1e-3)
check("M2 Poi(2) P(Y>=3)", 1 - sum(poisson_pmf(k, 2) for k in range(3)), 0.3233, 1e-3)
check("M2 Bin(100,0.5) Chebyshev bound for 15", 25 / 225, 0.1111, 1e-3)
check("M2 exp(2) median", log(2) / 2, 0.3466, 1e-3)
check("M2 Weibull(2,1000) survival at 1500", exp(-2.25), 0.1054, 1e-3)
check("M2 Weibull(2,1000) mean", 1000 * math.gamma(1.5), 886.2, 1e-4)
check("M2 Beta(2,5) mean", 2 / 7, 0.2857, 1e-3)
check("M2 Poi(3) P(X<=2)", sum(poisson_pmf(k, 3) for k in range(3)), 0.4232, 1e-3)

# ---------------------------------------------------------------- Module 3
check("M3 N(0,2) tail above 2", 1 - normal_cdf(2 / sqrt(2)), 0.0786, 1e-3)
check("M3 Poi(5) P(X=0)", exp(-5), 0.006738, 1e-4)
check("M3 triangular density area check",
      2 * 0.5 * 1 * 1, 1.0, 1e-9)
check("M3 ratio of normals is Cauchy at 1", 1 / (pi * 2), 0.1592, 1e-3)
check("M3 uniform sum below 0.5 area", 0.5 * 0.5 * 0.5, 0.125, 1e-9)
check("M3 beta-binomial mixture is uniform",
      comb(5, 2) * factorial(2) * factorial(3) / factorial(6), 1 / 6, 1e-9)

# ---------------------------------------------------------------- Module 4
check("M4 Bin(100,0.4) P(X<=45) with correction",
      normal_cdf((45.5 - 40) / sqrt(24)), 0.8693, 1e-3)
check("M4 exp(2) sample mean tail, n=50", 1 - normal_cdf((0.6 - 0.5) / (0.5 / sqrt(50))), 0.0786, 1e-3)
check("M4 Bin(20,0.5) P(X<=8) exact",
      sum(binom_pmf(k, 20, 0.5) for k in range(9)), 0.2517, 1e-3)
check("M4 Bin(20,0.5) P(X<=8) with correction",
      normal_cdf((8.5 - 10) / sqrt(5)), 0.2511, 1e-3)
check("M4 die sum above 660, n=180", 1 - normal_cdf((660.5 - 630) / sqrt(525)), 0.0918, 1e-3)
check("M4 Bin(50,0.3) P(X<=12) exact",
      sum(binom_pmf(k, 50, 0.3) for k in range(13)), 0.2229, 1e-3)
check("M4 Bin(50,0.3) P(X<=12) with correction",
      normal_cdf((12.5 - 15) / sqrt(10.5)), 0.2200, 1e-3)
check("M4 Wald variance, Poisson(2) with N(0,1)", 2 * (1 + 0), 2.0, 1e-9)
check("M4 mixture variance 0.4*4+0.6*9+between", 7.0 + 3.84, 10.84, 1e-9)

# ---------------------------------------------------------------- Module 5
check("M5 two-state stationary pi_1 for a=0.7,b=0.6", 0.4 / 0.7, 0.5714, 1e-3)
check("M5 stationary pi_1 for a=0.9,b=0.2", 0.2 / 0.3, 0.6667, 1e-3)
check("M5 P^3_{11} for a=0.9,b=0.2",
      0.2 / 0.3 + 0.1 / 0.3 * 0.7**3, 0.7810, 1e-3)
check("M5 Poisson(6) P(N_2=4) at rate 3", poisson_pmf(4, 6), 0.1339, 1e-3)
check("M5 Erlang T_4 mean at rate 0.5", 4 / 0.5, 8.0, 1e-9)
check("M5 Erlang T_4 CDF at 10, rate 0.5", gamma_cdf(10, 4, 0.5), 0.7350, 1e-3)
check("M5 Poisson rate 0.5, P(T1>3)", exp(-1.5), 0.2231, 1e-3)
check("M5 NHPP morning count", 40 + 36 / pi, 51.46, 1e-3)
check("M5 Poisson(2) no arrival in 20 min at rate 5", exp(-5 / 3), 0.1889, 1e-3)
check("M5 exponential gaps: median ln2/lambda, lambda=1.5", log(2) / 1.5, 0.4621, 1e-3)
check("M5 T_100 normal approx at 115", normal_cdf(1.5), 0.9332, 1e-3)
check("M5 Erlang exact T_100 at 115 (Poisson identity)", 1 - sum(poisson_pmf(k, 115) for k in range(100)), 0.9284, 1e-3)
check("M5 Ehrenfest stationary sums to one", sum(comb(6, i) for i in range(7)) / 2**6, 1.0, 1e-12)

print(f"{CHECKS} numerical checks run")
if FAILS:
    print(f"{len(FAILS)} FAILED:")
    for f in FAILS:
        print("  -", f)
    raise SystemExit(1)
print("All quoted numbers reproduced.")
