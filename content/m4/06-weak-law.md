---
title: Weak Law of Large Numbers
order: 6
slug: weak-law-of-large-numbers
minutes: 50
kind: Theory
blurb: The sample mean converges in probability, under finite variance and under Khinchine's finite-mean hypothesis.
objectives: Prove the weak law under a finite-variance hypothesis. || State Khinchine's theorem and explain why finite mean suffices. || Apply the law to Bernoulli trials, Monte Carlo integration and the empirical distribution. || Explain the difference between the weak and the strong law.
prereqs: Topics 4.4–4.5; Chebyshev's inequality (Topic 2.4).
---

# The sample mean settles down

The weak law of large numbers says that averages of independent observations concentrate near the population mean, in the sense of convergence in probability. It is the theorem that makes frequency an estimate of probability and simulation an estimate of an integral.

::thm{title="Theorem 4.6.1 (Weak law, finite variance)"}
Let $$X_1,X_2,\dots$$ be independent with common mean $$\mu$$ and variance $$\sigma^{2}<\infty$$, and let $$\bar X_n = \frac1n\sum_{i=1}^{n}X_i$$. Then for every $$\varepsilon>0$$,
$$
\Prob\big(|\bar X_n - \mu| > \varepsilon\big) \longrightarrow 0,
$$
i.e. $$\bar X_n \pto \mu$$.
::end

::proof{title="Proof (Chebyshev)"}
Linearity gives $$\E\bar X_n = \mu$$. Independence gives $$\Var(\bar X_n) = \frac{1}{n^{2}}\sum_{i=1}^{n}\Var X_i = \frac{\sigma^{2}}{n}$$. Chebyshev's inequality applied to $$\bar X_n$$ then yields
$$
\Prob\big(|\bar X_n - \mu| > \varepsilon\big) \le \frac{\Var(\bar X_n)}{\varepsilon^{2}} = \frac{\sigma^{2}}{n\varepsilon^{2}} \longrightarrow 0. \qquad \blacksquare
$$
::end

::thm{title="Theorem 4.6.2 (Khinchine's weak law)"}
Let $$X_1,X_2,\dots$$ be independent and identically distributed with $$\E|X_1|<\infty$$ and $$\E X_1 = \mu$$. Then $$\bar X_n \pto \mu$$.
::end

::proof{title="Proof sketch (the truncation method)"}
Assume for simplicity $$\mu = 0$$. Truncate: let $$Y_i = X_i\indicator{|X_i|\le n}$$ (the truncation level depends on $$n$$), and write $$\bar X_n = \bar Y_n + \bar R_n$$ where $$R_i = X_i - Y_i$$. Then
$$
\Prob(|\bar R_n| > \varepsilon) \le \frac{1}{\varepsilon}\E|R_1| = \frac{1}{\varepsilon}\E\big[|X_1|\indicator{|X_1|>n}\big] \to 0
$$
by integrability. For $$\bar Y_n$$, Chebyshev applies with a variance that is $$O(1)$$ times $$\E[Y_1^{2}]/n$$, where $$\E[Y_1^{2}]\le n\E|X_1|$$; hence the variance of $$\bar Y_n$$ is $$O(\E|X_1|/n)\to0$$, and its mean tends to zero because $$\E Y_1 = \E[X_1\indicator{|X_1|\le n}]\to0$$. Combining gives the result. The complete argument handles the centring carefully; see Durrett, §2.2. $$\blacksquare$$
::end

::ex{level="2" title="Example 4.6.3 (Bernoulli: frequency estimates probability)"}
For Bernoulli($$p$$) trials, $$\bar X_n$$ is the observed relative frequency of success, and the weak law says
$$
\Prob(|\bar X_n - p| > \varepsilon) \le \frac{p(1-p)}{n\varepsilon^{2}} \le \frac{1}{4n\varepsilon^{2}} .
$$
For $$\varepsilon = 0.01$$ and confidence $$0.95$$ we need $$1/(4n\cdot10^{-4})\le 0.05$$, i.e. $$n\ge 50{,}000$$. Chebyshev is honest but crude: the central limit theorem (Topic 4.9) gives the much smaller $$n \approx 9604$$ for the same accuracy, because it uses the shape of the distribution, not just its variance.
::end

::ex{level="2" title="Example 4.6.4 (Monte Carlo integration, justified)"}
To estimate $$I = \int_0^1 g(x)\mathrm{d}x$$, draw $$U_i$$ i.i.d. uniform and average $$g(U_i)$$. Since $$\E[g(U_1)] = I$$, the weak law gives
$$
\Prob\Big(\Big|\frac1n\sum_{i=1}^{n}g(U_i) - I\Big|>\varepsilon\Big) \le \frac{\Var(g(U_1))}{n\varepsilon^{2}},
$$
so the estimator is consistent. Its accuracy improves like $$1/\sqrt n$$ in standard deviation, which is why four times the work buys twice the precision. This is the theoretical basis of every simulation in the laboratory of this textbook.
::end

::ex{level="3" title="Example 4.6.5 (The empirical distribution function)"}
For i.i.d. $$X_1,\dots,X_n$$ with distribution function $$F$$, define
$$
\hat F_n(x) = \frac1n\sum_{i=1}^{n}\indicator{X_i \le x}.
$$
For each fixed $$x$$, the indicators are Bernoulli($$F(x)$$), so the weak law gives $$\hat F_n(x)\pto F(x)$$. The stronger statement, uniform in $$x$$, is the Glivenko–Cantelli theorem: $$\sup_x|\hat F_n(x)-F(x)|\asto0$$. The pointwise version is the weak law; the uniform version needs more.
::end

::remark{title="What the weak law does and does not say"}
It says: for large $$n$$, the probability that the sample mean is far from $$\mu$$ is small. It does **not** say that the sample mean converges along each realisation — that is the strong law (Topic 4.7). The difference is exactly the difference between "in probability" and "almost surely", and it is not a technicality: with only the weak law, one cannot assert that a single long simulation is accurate; one can only assert that most long simulations are.
::end

::warn{title="Common pitfall"}
Independence (or at least uncorrelatedness) cannot be dropped. Let $$X_i = X$$ for all $$i$$ with $$\Var X>0$$; then $$\bar X_n = X$$ for every $$n$$ and there is no convergence. Strong positive dependence can keep the average random forever. There are weaker sufficient conditions (mixing, ergodicity — Topic 5.2), but they must be stated.
::end

::exercise{title="Exercise 4.6.1" level="1"}
How large must $$n$$ be for Chebyshev to guarantee $$\Prob(|\bar X_n-\mu|\le 0.1)\ge 0.9$$ when $$\sigma = 2$$?
@@hint
$$4/(n\cdot 0.01)\le 0.1$$.
@@answer
Need $$\sigma^{2}/(n\varepsilon^{2})\le 0.1$$, i.e. $$4/(0.01n)\le 0.1$$, so $$n\ge 4000$$.
::end

::exercise{title="Exercise 4.6.2" level="2"}
Let $$X_i$$ be i.i.d. with mean $$\mu$$ and variance $$\sigma^{2}$$. Show that $$\frac{1}{n}\sum_i X_i^{2} \pto \E[X_1^{2}]$$.
@@hint
Apply the weak law to the sequence $$X_i^{2}$$, whose mean is $$\E[X_1^2]$$.
@@answer
The variables $$X_i^{2}$$ are i.i.d. with mean $$\E[X_1^{2}]<\infty$$ (finite because $$\sigma^{2}<\infty$$), so the weak law gives the result. Combined with $$\bar X_n\pto\mu$$ and continuity, this gives $$\frac1n\sum(X_i-\bar X_n)^{2}\pto\sigma^{2}$$ — the consistency of the sample variance.
::end

::exercise{title="Exercise 4.6.3" level="3"}
Show that the weak law holds for pairwise uncorrelated variables with uniformly bounded variances, but can fail if the variances grow.
@@hint
$$\Var(\bar X_n) = \frac{1}{n^{2}}\sum\sigma_i^{2}$$.
@@answer
If $$\sigma_i^{2}\le C$$ then $$\Var\bar X_n\le C/n\to0$$ and Chebyshev applies; uncorrelatedness is enough because the covariances vanish in the variance of the sum. If $$\sigma_i^{2} = i^{2}$$, then $$\Var\bar X_n = \frac{1}{n^{2}}\sum_{i\le n}i^{2}\approx n/3\to\infty$$, and Chebyshev gives nothing; indeed the average need not concentrate (take $$X_i = iZ$$ with $$Z$$ a fixed non-degenerate variable: the average is $$\approx \frac{n}{2}Z$$, which diverges).
::end

::ref{book="TB3" sec="Ch. 7, §7.2 (Weak Law of Large Numbers)"}
::ref{book="TB2" sec="Ch. 5, §5.2 (The law of large numbers)"}
