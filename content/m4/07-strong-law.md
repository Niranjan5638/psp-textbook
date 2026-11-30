---
title: Strong Law of Large Numbers
order: 7
slug: strong-law-of-large-numbers
minutes: 55
kind: Theory
blurb: Almost sure convergence of the sample mean, Kolmogorov's theorem, a proof under a fourth-moment hypothesis, and consequences.
objectives: State the strong law precisely and contrast it with the weak law. || Prove the strong law under a finite fourth moment. || Explain the role of the first moment and why it cannot be dropped. || Derive almost-sure versions of the Monte Carlo and empirical-distribution statements.
prereqs: Topics 4.4–4.6; Topic 4.8 for the Borel–Cantelli lemma used in the general proof.
---

# Almost sure, not merely likely

The strong law strengthens the weak law from convergence in probability to convergence almost surely. The difference is substantive: the weak law says that for large $$n$$ it is unlikely that the average is far from $$\mu$$; the strong law says that for almost every realisation, the numerical sequence of averages converges to $$\mu$$.

::thm{title="Theorem 4.7.1 (Strong law of large numbers, Kolmogorov)"}
Let $$X_1,X_2,\dots$$ be independent and identically distributed with $$\E|X_1|<\infty$$ and $$\E X_1 = \mu$$. Then
$$
\bar X_n = \frac{1}{n}\sum_{i=1}^{n}X_i \ \asto\ \mu .
$$
Conversely, if $$\bar X_n$$ converges almost surely to a finite limit then $$\E|X_1|<\infty$$ and the limit is $$\E X_1$$.
::end

The converse half is what makes the hypothesis sharp: the first moment is not a technical convenience but the exact condition for the strong law. For a symmetric stable law with index $$\alpha<1$$ (such as the Cauchy, $$\alpha=1$$) the average does not converge to a constant at all — see Exercise 3.9.2, where averaging Cauchy variables changes nothing.

::thm{title="Theorem 4.7.2 (Strong law under a fourth moment)"}
If $$X_1,X_2,\dots$$ are i.i.d. with $$\E X_1 = 0$$ and $$\E[X_1^{4}]<\infty$$, then $$\bar X_n \asto 0$$.
::end

::proof{title="Proof"}
Let $$S_n = \sum_{i=1}^{n}X_i$$. Expanding,
$$
\E[S_n^{4}] = \sum_i \E[X_i^{4}] + 6\sum_{i<j}\E[X_i^{2}]\E[X_j^{2}] = n\E[X_1^{4}] + 3n(n-1)\sigma^{4} \le C n^{2},
$$
using independence (all moments of odd order vanish by centring, and the only surviving cross terms are $$\E[X_i^2X_j^2] = \sigma^{4}$$). By Markov's inequality applied to the fourth power,
$$
\Prob\big(|S_n| > n\varepsilon\big) \le \frac{\E[S_n^{4}]}{n^{4}\varepsilon^{4}} \le \frac{C}{n^{2}\varepsilon^{4}} .
$$
Since $$\sum_n n^{-2}<\infty$$, the first Borel–Cantelli lemma (Topic 4.8) gives
$$
\Prob\big(|S_n|>n\varepsilon \text{ for infinitely many } n\big) = 0 .
$$
So for almost every $$\omega$$ there is $$N(\omega)$$ with $$|S_n(\omega)|\le n\varepsilon$$ for all $$n\ge N(\omega)$$, i.e. $$|\bar X_n(\omega)|\le\varepsilon$$ eventually. Taking $$\varepsilon = 1/k$$ over $$k$$ gives $$\bar X_n\to0$$ almost surely. $$\blacksquare$$
::end

::remark{title="What the general proof needs"}
Kolmogorov's proof for the first-moment case uses his maximal inequality and a truncation argument: replace $$X_i$$ by $$X_i\indicator{|X_i|\le i}$$, prove the strong law for the truncated variables with the maximal inequality, and control the remainder with the Borel–Cantelli lemma and $$\E|X_1|<\infty$$. The structure is the same as in the weak law's truncation proof (Theorem 4.6.2), with almost sure control replacing Chebyshev. See Durrett, §2.4, for the complete argument.
::end

::ex{level="2" title="Example 4.7.3 (Monte Carlo, almost surely)"}
With $$U_i$$ i.i.d. uniform and $$g$$ integrable, the strong law gives
$$
\frac1n\sum_{i=1}^{n}g(U_i) \ \asto\ \int_0^1 g(x)\,\mathrm{d}x .
$$
The practical content: a single sufficiently long simulation converges, not merely "most simulations". This is why one long run is preferred to many short ones when estimating a single integral.
::end

::ex{level="2" title="Example 4.7.4 (Normal numbers)"}
Let $$X_i$$ be the digits in the binary expansion of $$\omega\in[0,1)$$. For Lebesgue-almost every $$\omega$$, the digits are i.i.d. Bernoulli($$1/2$$) (this is a model statement, provable by the product structure of the binary expansion), so the strong law gives
$$
\frac{1}{n}\#\{i\le n : X_i = 1\} \to \frac12 \quad \text{a.s.}
$$
Hence almost every real number has, in every base, each digit with the expected frequency — Borel's normal number theorem. The exceptional set is non-empty (the number $$0.1111\ldots$$ in base 2) but has measure zero.
::end

::ex{level="3" title="Example 4.7.5 (Glivenko–Cantelli, sketched)"}
For the empirical distribution function $$\hat F_n$$, the strong law gives $$\hat F_n(x)\asto F(x)$$ for each fixed $$x$$. Uniformity in $$x$$ requires a grid argument: on a finite grid $$x_1<\cdots<x_m$$ with $$F(x_{k+1})-F(x_k)<\varepsilon$$, all $$\hat F_n(x_k)\to F(x_k)$$ simultaneously a.s. (a finite intersection of probability-one events), and monotonicity of both functions extends the bound between grid points. The conclusion is $$\sup_x|\hat F_n(x)-F(x)|\asto0$$. The proof is worth reading once: it shows how a pointwise almost-sure statement becomes uniform by exploiting monotonicity.
::end

::warn{title="Common pitfall"}
The strong law does not say that the *set* of $$\omega$$ for which convergence fails is empty; it says it has probability zero. Nor does it say anything about the rate: the strong law gives no error bound, and for that one needs the central limit theorem (for fluctuations) or large-deviation theory (for tail probabilities). Finally, the law requires identically distributed variables; for independent but non-identically distributed sequences the hypotheses are the Kolmogorov condition $$\sum_n \Var(X_n)/n^{2}<\infty$$ (for centred variables), which is the subject of the strong law for independent sequences.
::end

::exercise{title="Exercise 4.7.1" level="1"}
State the difference between the weak and strong laws in one sentence each, and say which one justifies the claim "this simulation will converge".
@@hint
Convergence in probability versus almost surely.
@@answer
Weak: $$\Prob(|\bar X_n-\mu|>\varepsilon)\to0$$ for each $$\varepsilon$$. Strong: $$\Prob(\lim_n\bar X_n = \mu) = 1$$. Only the strong law justifies a statement about a single realised sequence, so it is the one behind "this long simulation converges".
::end

::exercise{title="Exercise 4.7.2" level="2"}
Let $$X_i$$ be i.i.d. with $$\E X_1 = \mu$$ and $$\Var X_1 = \sigma^{2}$$. Show that $$\frac1n\sum_{i=1}^{n}(X_i-\bar X_n)^{2}\asto\sigma^{2}$$.
@@hint
Write the sum as $$\frac1n\sum X_i^{2} - \bar X_n^{2}$$ and apply the strong law twice.
@@answer
$$\frac1n\sum X_i^{2}\asto\E[X_1^{2}]$$ and $$\bar X_n^{2}\asto\mu^{2}$$, so the difference converges a.s. to $$\E[X_1^{2}]-\mu^{2} = \sigma^{2}$$. Both limits hold simultaneously because the intersection of two probability-one events has probability one.
::end

::exercise{title="Exercise 4.7.3" level="3"}
Show that if $$X_i$$ are independent with $$\E X_i = 0$$ and $$\sum_i \E[X_i^{4}]/i^{4}<\infty$$ then $$\bar X_n\asto0$$.
@@hint
Use the fourth-moment Chebyshev bound with the sum over $$n$$ of $$\E[S_n^4]/n^4$$ and Borel–Cantelli.
@@answer
From the expansion, $$\E[S_n^{4}]\le C\big(\sum_{i\le n}\E X_i^{4} + (\sum_{i\le n}\E X_i^{2})^{2}\big)$$. The hypothesis makes $$\sum_n \E[S_n^{4}]/n^{4}<\infty$$ (the first part by Fubini, the second by Kronecker's lemma applied to the convergent series of variances), so $$\sum_n\Prob(|S_n|>n\varepsilon)<\infty$$; Borel–Cantelli then gives the result.
::end

::ref{book="TB3" sec="Ch. 7, §7.3 (Strong Law of Large Numbers)"}
::ref{book="TB2" sec="Ch. 5, §5.3 (On a proof of the strong LLN)"}
