---
title: Properties and Applications of Conditional Expectation
order: 2
slug: properties-of-conditional-expectation
minutes: 55
kind: Theory
blurb: Linearity, the tower property, taking out what is known, independence, the law of total expectation and total variance.
objectives: State and prove the main properties of conditional expectation. || Apply the tower property and the law of total expectation and variance. || Recognise when a conditional expectation simplifies because of independence. || Compute variances of mixtures and random sums.
prereqs: Topic 4.1.
---

# The working rules

Conditional expectation obeys the rules of ordinary expectation, plus three that are specific to conditioning. Together they reduce most computations to algebra.

::thm{title="Theorem 4.2.1 (Properties)"}
Let $$X, Y$$ be integrable and $$a,b\in\mathbb{R}$$. Then, almost surely:

1. **linearity:** $$\E[aX+bY\given\mathcal{G}] = a\E[X\given\mathcal{G}] + b\E[Y\given\mathcal{G}]$$;
2. **taking out what is known:** if $$Z$$ is bounded and $$\mathcal{G}$$-measurable, $$\E[ZX\given\mathcal{G}] = Z\,\E[X\given\mathcal{G}]$$;
3. **independence:** if $$X$$ is independent of $$\mathcal{G}$$, $$\E[X\given\mathcal{G}] = \E X$$;
4. **tower property:** if $$\mathcal{H}\subseteq\mathcal{G}$$ then $$\E\big[\E[X\given\mathcal{G}]\given\mathcal{H}\big] = \E[X\given\mathcal{H}]$$;
5. **monotonicity:** if $$X\le Y$$ a.s. then $$\E[X\given\mathcal{G}]\le\E[Y\given\mathcal{G}]$$;
6. **conditional Jensen:** for convex $$g$$, $$g(\E[X\given\mathcal{G}])\le\E[g(X)\given\mathcal{G}]$$.
::end

::proof{title="Proof of (2) and (4); the rest are similar"}
*(2)* We first record a lemma: if $$W$$ is bounded and $$\mathcal{G}$$-measurable, then $$\E[\E[X\given\mathcal{G}]\,W] = \E[XW]$$. For a simple $$W = \sum_k c_k\indicator{G_k}$$ with $$G_k\in\mathcal{G}$$, the identity is linearity plus Definition 4.1.1(2) applied to each $$G_k$$; for general bounded $$W$$, approximate by simple functions and pass to the limit (dominated convergence). Applying the lemma with $$W = Z\indicator{G}$$ for $$G\in\mathcal{G}$$ gives
$$
\E\big[Z\,\E[X\given\mathcal{G}]\indicator{G}ig] = \E[X\,Z\indicator{G}]
$$
for every $$G\in\mathcal{G}$$. Since $$Z\E[X\given\mathcal{G}]$$ is $$\mathcal{G}$$-measurable, it satisfies both defining properties for $$ZX$$, hence equals $$\E[ZX\given\mathcal{G}]$$ by uniqueness.

*(4)* Put $$Y = \E[X\given\mathcal{G}]$$. The variable $$\E[Y\given\mathcal{H}]$$ is $$\mathcal{H}$$-measurable by definition. For $$H\in\mathcal{H}$$ we have $$H\in\mathcal{G}$$ (because $$\mathcal{H}\subseteq\mathcal{G}$$), so
$$
\E\big[\E[Y\given\mathcal{H}]\indicator{H}\big] = \E[Y\indicator{H}] = \E\big[\E[X\given\mathcal{G}]\indicator{H}\big] = \E[X\indicator{H}],
$$
the first equality by the definition of $$\E[Y\given\mathcal{H}]$$ and the last by the definition of $$\E[X\given\mathcal{G}]$$ applied to the set $$H\in\mathcal{G}$$. Hence $$\E[Y\given\mathcal{H}]$$ satisfies the defining properties of $$\E[X\given\mathcal{H}]$$, and uniqueness gives the tower property. $$\blacksquare$$
::end

::thm{title="Theorem 4.2.2 (Law of total expectation)"}
For integrable $$X$$ and any sigma-algebra $$\mathcal{G}$$, $$\E\big[\E[X\given\mathcal{G}]\big] = \E X$$. In particular, for a discrete $$Y$$,
$$
\E X = \sum_y \E[X\given Y=y]\,\Prob(Y=y),
$$
and for a continuous $$Y$$, $$\E X = \int \E[X\given Y=y]\,f_Y(y)\,\mathrm{d}y$$.
::end

::proof{title="Proof"}
Apply the tower property with $$\mathcal{H} = \{\emptyset,\Omega\}$$, the trivial sigma-algebra. Since $$\E[X\given\{\emptyset,\Omega\}] = \E X$$ (a constant is the only measurable function), the tower gives $$\E X = \E[\E[X\given\mathcal{G}]]$$. The discrete and continuous forms follow by evaluating the expectation of the function $$y\mapsto\E[X\given Y=y]$$ against the law of $$Y$$. $$\blacksquare$$
::end

::thm{title="Theorem 4.2.3 (Law of total variance)"}
$$
\Var(X) = \E\big[\Var(X\given Y)\big] + \Var\big(\E[X\given Y]\big).
$$
::end

::proof{title="Proof"}
Write $$\mu = \E X$$ and $$g(Y) = \E[X\given Y]$$. Then
$$
\Var X = \E[(X-\mu)^{2}] = \E\big[(X - g(Y) + g(Y) - \mu)^{2}\big] = \E[(X-g(Y))^{2}] + 2\E[(X-g(Y))(g(Y)-\mu)] + \E[(g(Y)-\mu)^{2}].
$$
The middle term vanishes because, conditionally on $$Y$$, $$\E[X-g(Y)\given Y] = 0$$ and $$g(Y)-\mu$$ is a function of $$Y$$ (tower property and "taking out what is known"). The first term is $$\E[\Var(X\given Y)]$$ and the third is $$\Var(g(Y))$$. $$\blacksquare$$
::end

The decomposition is worth reading aloud: total variability equals the average variability *within* groups plus the variability *between* groups. Every analysis-of-variance table is an instance of it.

::ex{level="2" title="Example 4.2.4 (Variance of a mixture)"}
A machine runs in two modes. In mode 1 (probability $$0.4$$) the output is $$\normal(10,4)$$; in mode 2 (probability $$0.6$$) it is $$\normal(14,9)$$. Then
$$
\E X = 0.4(10)+0.6(14) = 12.4,
$$
$$
\E[\Var(X\given M)] = 0.4(4)+0.6(9) = 7.0,\qquad \Var(\E[X\given M]) = 0.4(10-12.4)^{2}+0.6(14-12.4)^{2} = 2.304+1.536 = 3.84,
$$
so $$\Var X = 7.0 + 3.84 = 10.84$$. Note the total variance exceeds both conditional variances: mixing adds variance between groups.
::end

::ex{level="3" title="Example 4.2.5 (Wald's identity, proved)"}
Let $$N$$ be a non-negative integer-valued variable and $$X_1,X_2,\dots$$ i.i.d., independent of $$N$$, with $$S_N = \sum_{i=1}^{N}X_i$$. Then
$$
\E[S_N\given N] = N\,\E X_1 \implies \E S_N = \E N\,\E X_1,
$$
using linearity conditionally on $$N$$ and then total expectation. For the variance,
$$
\Var(S_N\given N) = N\Var(X_1),
$$
so by total variance $$\Var S_N = \E N\Var X_1 + (\E X_1)^{2}\Var N$$. With $$N\sim\Poi(\lambda)$$ and $$X_i\sim\normal(\mu,\sigma^{2})$$ this gives $$\Var S_N = \lambda(\sigma^{2}+\mu^{2})$$, the compound Poisson variance.
::end

::ex{level="2" title="Example 4.2.6 (Conditioning to compute a probability)"}
A fair die is rolled; then a fair coin is tossed as many times as the die shows. Find the probability of zero heads. Condition on the die $$N$$:
$$
\Prob(\text{no heads}) = \E\big[2^{-N}\big] = \frac16\sum_{n=1}^{6}2^{-n} = \frac16\Big(1 - \frac{1}{64}\Big)\cdot 2 = \frac{21}{192} = \frac{7}{64} \approx 0.1094 .
$$
The step $$\Prob(\text{no heads}\given N = n) = 2^{-n}$$ is elementary; conditioning turns a two-stage problem into one average.
::end

::warn{title="Common pitfall"}
$$\E[X\given Y] = \E X$$ requires independence, not merely zero correlation. Conversely, $$\E[g(Y)X\given Y] = g(Y)\E[X\given Y]$$ requires only that $$g(Y)$$ be measurable with respect to $$Y$$ — no independence. And the tower property is one-directional: you may always condition down (from $$\mathcal{G}$$ to $$\mathcal{H}\subseteq\mathcal{G}$$), never up.
::end

::exercise{title="Exercise 4.2.1" level="1"}
$$X\sim\Poi(\lambda)$$ and given $$X$$ the variable $$Y$$ is $$\Bin(X,p)$$. Find $$\E Y$$ and $$\Var Y$$.
@@hint
$$\E[Y\given X] = pX$$, $$\Var(Y\given X) = Xp(1-p)$$.
@@answer
$$\E Y = p\lambda$$. $$\Var Y = \E[Xp(1-p)] + \Var(pX) = \lambda p(1-p) + p^{2}\lambda = \lambda p$$. (Indeed $$Y\sim\Poi(\lambda p)$$ by thinning, whose mean and variance both equal $$\lambda p$$.)
::end

::exercise{title="Exercise 4.2.2" level="2"}
Let $$X\sim\Unif(0,1)$$, and given $$X=x$$ let $$Y\sim\Unif(0,x)$$. Find $$\E Y$$ and $$\Var Y$$.
@@hint
$$\E[Y\given X] = X/2$$, $$\Var(Y\given X) = X^{2}/12$$.
@@answer
$$\E Y = 1/4$$. $$\Var Y = \E[X^{2}/12] + \Var(X/2) = \frac{1}{12}\cdot\frac13 + \frac14\cdot\frac{1}{12} = \frac{1}{36}+\frac{1}{48} = \frac{7}{144} \approx 0.0486$$.
::end

::exercise{title="Exercise 4.2.3" level="3"}
Show that for square-integrable $$X$$ and any sigma-algebra $$\mathcal{G}$$, $$\E[(X-\E X)^{2}] = \E[\Var(X\given\mathcal{G})] + \E[(\E[X\given\mathcal{G}]-\E X)^{2}]$$, and interpret the second term as the part of the variance explained by $$\mathcal{G}$$.
@@hint
This is the total variance formula written out; identify $$\Var(\E[X\given\mathcal{G}])$$.
@@answer
The identity is Theorem 4.2.3 with the two terms named. The second term, $$\E[(\E[X\given\mathcal{G}]-\E X)^{2}] = \Var(\E[X\given\mathcal{G}])$$, is the variance of the prediction, i.e. the variance *explained* by the information in $$\mathcal{G}$$; the first is the average residual variance. Their ratio is the population $$R^{2}$$ of the prediction, which equals $$\rho^{2}$$ in the bivariate normal case (Example 3.7.9).
::end

::ref{book="TB3" sec="Ch. 4, §4.5 (Conditional Expectation: properties and the variance formula)"}
::ref{book="TB2" sec="Ch. 6, §6.2 (Total expectation and other properties) and §6.3 (Variance formula)"}
