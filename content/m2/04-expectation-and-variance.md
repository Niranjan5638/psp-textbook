---
title: Expectation and Variance of Random Variables
order: 4
slug: expectation-and-variance
minutes: 60
kind: Theory
blurb: Expectation as a Lebesgue integral, linearity without independence, variance identities, moments and moment inequalities.
objectives: Compute expectations of discrete and continuous random variables from the definition. || Use linearity of expectation and the law of the unconscious statistician with justification. || Derive and apply the variance identities. || Apply Markov's, Chebyshev's and Jensen's inequalities.
prereqs: Topics 2.2–2.3; series and improper integrals.
---

# Expectation as a weighted average

The expectation of a random variable is its probability-weighted average value. For a discrete variable it is a sum; for a continuous variable it is an integral; and both are instances of the Lebesgue integral with respect to the distribution.

::def{title="Definition 2.4.1 (Expectation)"}
Let $$X$$ be a random variable on $$(\Omega,\mathcal{F},\Prob)$$.

- If $$X$$ is discrete with pmf $$p_X$$ and $$\sum_x |x|\,p_X(x) < \infty$$, then
$$
\E[X] = \sum_{x}x\,p_X(x).
$$
- If $$X$$ has density $$f$$ and $$\int |x|f(x)\,\mathrm{d}x < \infty$$, then
$$
\E[X] = \int_{-\infty}^{\infty}x\,f(x)\,\mathrm{d}x.
$$
- In general, $$\E[X] = \int_\Omega X\,\mathrm{d}\Prob$$, the Lebesgue integral with respect to $$\Prob$$.

If the relevant sum or integral of $$|x|$$ diverges, the expectation is said **not to exist**.
::end

The absolute-integrability condition is not pedantry. For the Cauchy density $$f(x) = 1/(\pi(1+x^2))$$ the integral of $$x f(x)$$ is not absolutely convergent, and different summation schemes give different answers; the expectation simply does not exist, even though the distribution is perfectly well behaved and symmetric.

::ex{level="2" title="Example 2.4.2 (A symmetric distribution with no mean)"}
Let $$X$$ have the Cauchy density above. Then $$\int_{-a}^{a}x f(x)\mathrm{d}x = 0$$ for every $$a$$ by symmetry, but $$\int |x|f(x)\mathrm{d}x = \infty$$ since the integrand behaves like $$1/(\pi|x|)$$ at infinity and $$\int^\infty \mathrm{d}x/x$$ diverges. The truncated integrals tend to different limits depending on how the truncation is done. Hence $$\E[X]$$ does not exist. This is the standard counterexample to "symmetry implies mean zero".
::end

# Properties

::thm{title="Theorem 2.4.3 (Linearity of expectation)"}
For random variables $$X, Y$$ with finite expectations and constants $$a, b \in \mathbb{R}$$,
$$
\E[aX + bY] = a\E[X] + b\E[Y].
$$
No independence assumption is needed.
::end

::proof{title="Proof (discrete case)"}
Let $$X$$ take values $$x_i$$ and $$Y$$ values $$y_j$$, with joint pmf $$p(x_i,y_j)$$. Then
$$
\E[aX+bY] = \sum_{i,j}(ax_i + by_j)p(x_i,y_j) = a\sum_i x_i\sum_j p(x_i,y_j) + b\sum_j y_j\sum_i p(x_i,y_j) = a\E[X] + b\E[Y],
$$
using absolute convergence to split the double sum. The general case is the linearity of the Lebesgue integral. $$\blacksquare$$
::end

Linearity is the single most useful fact in the subject. It converts expectations of complicated sums into sums of simple expectations, and it holds regardless of dependence — a point worth emphasising, since variance does not behave this way.

::thm{title="Theorem 2.4.4 (Law of the unconscious statistician)"}
If $$X$$ has pmf $$p_X$$ or density $$f_X$$ and $$g$$ is a real function for which $$\E|g(X)| < \infty$$, then
$$
\E[g(X)] = \sum_{x}g(x)p_X(x)
\qquad\text{or}\qquad
\E[g(X)] = \int_{-\infty}^{\infty}g(x)f_X(x)\,\mathrm{d}x .
$$
::end

::proof{title="Proof sketch"}
For a discrete $$X$$, group the sum over values of $$Y = g(X)$$: $$\E[g(X)] = \sum_y y\,\Prob(Y=y) = \sum_y y\sum_{x:g(x)=y}p_X(x) = \sum_x g(x)p_X(x)$$. For a continuous $$X$$, the result is the change-of-variables formula for the pushforward measure, valid because $$g$$ is measurable; a complete proof is the standard measure-theoretic change of variables. $$\blacksquare$$
::end

The name is a joke with a purpose: you do not need the distribution of $$g(X)$$ to compute its expectation. This saves enormous work — for instance $$\E[X^{2}]$$ is a single integral even though the density of $$X^{2}$$ may be unpleasant.

::prop{title="Proposition 2.4.5 (Expectation of a non-negative integer-valued variable)"}
If $$X$$ takes values in $$\{0,1,2,\dots\}$$ then
$$
\E[X] = \sum_{k \ge 0}\Prob(X > k).
$$
::end

::proof{title="Proof"}
$$\sum_{k\ge0}\Prob(X>k) = \sum_{k\ge0}\sum_{j>k}\Prob(X=j) = \sum_{j\ge1}\Prob(X=j)\sum_{k=0}^{j-1}1 = \sum_{j\ge1}j\,\Prob(X=j) = \E[X]$$, the interchange of summation being justified by non-negativity (Tonelli). $$\blacksquare$$
::end

# Variance and moments

::def{title="Definition 2.4.6 (Variance, standard deviation, moments)"}
For a random variable with $$\E[X^{2}]<\infty$$:
$$
\Var(X) = \E\big[(X-\E X)^{2}\big], \qquad \sigma_X = \sqrt{\Var(X)} .
$$
The $$k$$-th **moment** is $$\E[X^{k}]$$ and the $$k$$-th **central moment** is $$\E[(X-\E X)^{k}]$$.
::end

::thm{title="Theorem 2.4.7 (Computational identity and scaling)"}
$$\Var(X) = \E[X^{2}] - (\E X)^{2}$$, and $$\Var(aX+b) = a^{2}\Var(X)$$.
::end

::proof{title="Proof"}
Expanding the square,
$$
\E[(X-\mu)^{2}] = \E[X^{2} - 2\mu X + \mu^{2}] = \E[X^{2}] - 2\mu\E[X] + \mu^{2} = \E[X^{2}] - \mu^{2},
$$
with $$\mu = \E[X]$$, using linearity. For the scaling, $$\E[aX+b] = a\mu + b$$, so
$$
\Var(aX+b) = \E\big[(aX + b - a\mu - b)^{2}\big] = \E[a^{2}(X-\mu)^{2}] = a^{2}\Var(X). \qquad \blacksquare
$$
::end

::thm{title="Theorem 2.4.8 (Variance of a sum)"}
For random variables with finite second moments,
$$
\Var\Big(\sum_{i=1}^{n}X_i\Big) = \sum_{i=1}^{n}\Var(X_i) + 2\sum_{i<j}\Cov(X_i,X_j).
$$
If the $$X_i$$ are pairwise uncorrelated the covariance terms vanish and the variances add.
::end

::proof{title="Proof"}
Let $$\mu_i = \E X_i$$ and $$S = \sum_i X_i$$ with $$\E S = \sum_i\mu_i$$. Then
$$
\Var(S) = \E\Big[\Big(\sum_i (X_i-\mu_i)\Big)^{2}\Big] = \sum_i\E[(X_i-\mu_i)^{2}] + \sum_{i\ne j}\E[(X_i-\mu_i)(X_j-\mu_j)],
$$
and the second sum is $$2\sum_{i<j}\Cov(X_i,X_j)$$ by symmetry of covariance. $$\blacksquare$$
::end

::ex{level="2" title="Example 2.4.9 (Mean and variance of the binomial)"}
Let $$X = \sum_{i=1}^{n}X_i$$ with $$X_i$$ independent Bernoulli($$p$$). Then $$\E[X_i] = p$$ and $$\Var(X_i) = p(1-p)$$ since $$\E[X_i^2] = p$$. By linearity $$\E[X] = np$$; by independence (hence uncorrelatedness) $$\Var(X) = np(1-p)$$. The computation is almost trivial with indicators and painful without them: this is the standard argument for using indicators.
::end

::ex{level="2" title="Example 2.4.10 (Mean of the geometric)"}
For $$X$$ geometric with $$\Prob(X=k) = q^{k-1}p$$, $$q = 1-p$$,
$$
\E[X] = \sum_{k\ge1}k q^{k-1}p = p\frac{\mathrm{d}}{\mathrm{d}q}\sum_{k\ge0}q^{k} = p\frac{\mathrm{d}}{\mathrm{d}q}\frac{1}{1-q} = \frac{p}{(1-q)^{2}} = \frac{1}{p}.
$$
The trick — differentiating a geometric series — is worth remembering; the same device gives $$\E[X^{2}]$$ and hence $$\Var(X) = q/p^{2}$$.
::end

# Moment inequalities

::thm{title="Theorem 2.4.11 (Markov and Chebyshev)"}
For $$X \ge 0$$ and $$a>0$$, $$\Prob(X \ge a) \le \E[X]/a$$. Consequently, for any random variable with finite variance and any $$\varepsilon>0$$,
$$
\Prob(|X - \E X| \ge \varepsilon) \le \frac{\Var(X)}{\varepsilon^{2}}.
$$
::end

::proof{title="Proof"}
Since $$X \ge a\indicator{\{X\ge a\}}$$ pointwise, monotonicity of expectation gives $$\E[X] \ge a\Prob(X\ge a)$$. For Chebyshev, apply Markov to the non-negative variable $$(X-\E X)^{2}$$ with $$a = \varepsilon^{2}$$. $$\blacksquare$$
::end

::thm{title="Theorem 2.4.12 (Jensen's inequality)"}
If $$g$$ is convex and $$\E|X|<\infty$$, $$\E|g(X)|<\infty$$, then $$g(\E X) \le \E[g(X)]$$. For concave $$g$$ the inequality reverses.
::end

::proof{title="Proof sketch"}
A convex function lies above each of its tangent lines: for every $$m$$ there is a constant $$c$$ with $$g(x) \ge g(m) + c(x-m)$$. Take $$m = \E X$$ and take expectations: $$\E[g(X)] \ge g(\E X) + c(\E X - \E X) = g(\E X)$$. The existence of the supporting line at an interior point is the defining property of convexity; at the boundary a subgradient argument is used. $$\blacksquare$$
::end

::ex{level="2" title="Example 2.4.13 (Chebyshev in use)"}
If $$X \sim \Bin(100, 0.5)$$ then $$\E X = 50$$ and $$\Var X = 25$$. Chebyshev gives
$$
\Prob(|X - 50| \ge 15) \le \frac{25}{225} \approx 0.111 .
$$
The exact value is about $$0.003$$. The bound is valid but weak; its value is that it needs only the first two moments, and it is the engine of the weak law of large numbers in Topic 4.6.
::end

::warn{title="Common pitfall"}
$$\E[XY] = \E[X]\E[Y]$$ requires independence (or at least uncorrelatedness); $$\E[X+Y] = \E X + \E Y$$ does not. Similarly $$\Var(X+Y) = \Var X + \Var Y$$ requires zero covariance, not merely finite variances. Mixing the two rules is the most common error in this topic.
::end

# Summary and key results

::key{title="Key results of this topic"}
- $$\E[X]$$ is the probability-weighted average; it exists only if the absolute sum or integral converges.
- Linearity holds always; multiplicativity needs independence.
- $$\E[g(X)]$$ may be computed from the law of $$X$$ without finding the law of $$g(X)$$.
- $$\Var(X) = \E[X^{2}] - (\E X)^{2}$$, $$\Var(aX+b) = a^{2}\Var X$$, and variances add for uncorrelated variables.
- Markov, Chebyshev and Jensen bound probabilities and expectations from moments alone.
::end

::exercise{title="Exercise 2.4.1" level="1"}
$$X$$ takes values $$-1, 0, 2$$ with probabilities $$0.3, 0.5, 0.2$$. Find $$\E X$$, $$\E[X^{2}]$$ and $$\Var X$$.
@@hint
Compute the second moment first.
@@answer
$$\E X = -0.3 + 0 + 0.4 = 0.1$$; $$\E[X^{2}] = 0.3 + 0 + 0.8 = 1.1$$; $$\Var X = 1.1 - 0.01 = 1.09$$.
::end

::exercise{title="Exercise 2.4.2" level="2"}
Let $$X \sim \Unif(0,1)$$. Compute $$\E[X]$$, $$\Var X$$ and $$\E[e^{X}]$$.
@@hint
Integrate; the last is $$\int_0^1 e^x\mathrm{d}x$$.
@@answer
$$\E X = 1/2$$; $$\E[X^2] = 1/3$$ so $$\Var X = 1/3 - 1/4 = 1/12$$; $$\E[e^{X}] = e - 1 \approx 1.718$$. Note $$\E[e^X] > e^{\E X} = \sqrt{e}\approx 1.649$$, consistent with Jensen since $$\exp$$ is convex.
::end

::exercise{title="Exercise 2.4.3" level="3"}
Let $$X$$ have the density $$f(x) = 2x^{-3}$$ for $$x \ge 1$$. Show that $$\E X = 2$$ but $$\Var X = \infty$$.
@@hint
Integrate $$x\cdot 2x^{-3}$$ and $$x^2\cdot 2x^{-3}$$.
@@answer
$$\E X = \int_1^\infty 2x^{-2}\mathrm{d}x = 2$$. $$\E[X^{2}] = \int_1^\infty 2x^{-1}\mathrm{d}x = \infty$$, so the variance is infinite. This is a Pareto-type tail: the mean exists but the second moment does not, so Chebyshev's inequality cannot be applied, although the weak law still holds (Khinchine's version) because the mean exists.
::end

::ref{book="TB3" sec="Ch. 3, §3.1 (Moments of a distribution function) and §3.3 (Some moment inequalities)"}
::ref{book="TB2" sec="Ch. 3, §2.1–§2.4 (Expectation, Jensen's inequality) and §3.1–§3.3 (Variance)"}
