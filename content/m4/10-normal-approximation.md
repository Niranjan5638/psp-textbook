---
title: Normal Approximation and the Berry–Esseen Theorem
order: 10
slug: normal-approximation
minutes: 50
kind: Theory
blurb: Using the CLT quantitatively, continuity correction, and the Berry–Esseen error bound.
objectives: Apply the normal approximation with a continuity correction. || State the Berry–Esseen theorem and interpret its constant and rate. || Estimate the sample size needed for a given accuracy. || Explain why the bound is worst for lattice and skewed distributions.
prereqs: Topic 4.9; Topic 2.8 for the third moments of the standard families.
---

# From limit theorem to numerical tool

The CLT is an asymptotic statement. Using it requires an error estimate, and the sharp classical one is the Berry–Esseen theorem: the normal approximation to the distribution of a standardised sum is accurate to order $$1/\sqrt n$$, uniformly in $$x$$.

::thm{title="Theorem 4.10.1 (Berry–Esseen)"}
Let $$X_1,\dots,X_n$$ be independent and identically distributed with $$\E X_1 = \mu$$, $$\Var X_1 = \sigma^{2}>0$$ and $$\rho = \E|X_1-\mu|^{3}<\infty$$. Let $$F_n$$ be the distribution function of $$Z_n = \sqrt n(\bar X_n - \mu)/\sigma$$. Then there is a universal constant $$C$$ with
$$
\sup_{x\in\mathbb{R}}\big|F_n(x) - \Phi(x)\big| \le C\,\frac{\rho}{\sigma^{3}\sqrt n}.
$$
The smallest constant known to work for all distributions is below $$0.5$$; the often-quoted value $$C = 0.4748$$ is due to Shevtsova.
::end

::proof{title="Proof sketch (where the $$1/\sqrt n$$ comes from)"}
Write $$\varphi$$ for the characteristic function of $$(X_1-\mu)/\sigma$$. Expanding to third order, $$\varphi(t) = 1 - t^{2}/2 + O(|t|^{3}\rho/\sigma^{3})$$. Then
$$
\log\varphi_{Z_n}(t) = n\log\varphi\Big(\frac{t}{\sqrt n}\Big) = -\frac{t^{2}}{2} + O\Big(\frac{|t|^{3}\rho}{\sigma^{3}\sqrt n}\Big)
$$
uniformly for $$|t|\le c\sqrt n$$. Hence $$\varphi_{Z_n}$$ differs from $$e^{-t^{2}/2}$$ by a term of order $$|t|^{3}/\sqrt n$$. The inversion formula expresses the difference of distribution functions as an integral of the difference of characteristic functions; splitting the integral at $$|t| = \sqrt n$$ (where the Gaussian factor is already small) produces the bound $$C\rho/(\sigma^{3}\sqrt n)$$. The constant comes from the explicit estimates in the two ranges. $$\blacksquare$$
::end

::ex{level="2" title="Example 4.10.2 (How good is the approximation for a binomial?)"}
For $$X\sim\Bin(n,p)$$, $$\rho = \E|X-np|^{3}$$ is of order $$np(1-p)\sqrt{np(1-p)}$$ in the balanced case, so the Berry–Esseen bound reads roughly
$$
\sup_x|F_n(x)-\Phi(x)| \le \frac{C}{\sqrt{np(1-p)}} .
$$
For $$n = 100$$, $$p = 1/2$$: bound $$\approx 0.4748/5 \approx 0.095$$, while the actual maximum error is about $$0.012$$. The bound is safe by an order of magnitude, which is typical: Berry–Esseen is a worst-case guarantee, not a realistic error estimate.
::end

::ex{level="2" title="Example 4.10.3 (Continuity correction, quantified)"}
Approximating $$\Prob(X\le k)$$ for integer-valued $$X$$ by $$\Phi\big((k+1/2-np)/\sqrt{np(1-p)}\big)$$ rather than $$\Phi\big((k-np)/\sqrt{npq}\big)$$ removes an error of order $$1/\sqrt n$$ entirely at the lattice level. For $$X\sim\Bin(20,0.5)$$ and $$k=8$$: without correction $$\Phi(-0.894) = 0.1857$$; with correction $$\Phi(-0.671) = 0.2511$$; exact $$0.2517$$. The correction improves the third decimal place and costs nothing.
::end

::thm{title="Theorem 4.10.4 (Lattice refinement: the Edgeworth correction) — supplementary"}
For sums of i.i.d. lattice variables with finite third moment, the distribution function satisfies
$$
F_n(x) = \Phi(x) + \frac{\gamma}{6\sqrt n}(1-x^{2})\varphi(x) + O\Big(\frac{1}{n}\Big),
$$
where $$\gamma = \E[(X_1-\mu)^{3}]/\sigma^{3}$$ is the skewness. The leading error term therefore vanishes at $$x = \pm1$$ and changes sign with the skewness, which is why symmetric distributions are approximated better than skewed ones of the same $$\rho$$.
::end

::proof{title="Proof sketch"}
Carry the characteristic-function expansion to third order instead of stopping at second, invert, and collect terms of order $$n^{-1/2}$$; the Hermite polynomial $$1-x^{2}$$ arises from the Fourier transform of $$t^{3}e^{-t^{2}/2}$$. The remainder is controlled as in Berry–Esseen. $$\blacksquare$$
::end

::ex{level="3" title="Example 4.10.5 (Choosing a sample size)"}
To guarantee that the normal approximation to the distribution of $$\bar X_n$$ is within $$0.01$$ uniformly, Berry–Esseen requires
$$
\frac{C\rho}{\sigma^{3}\sqrt n}\le 0.01 \implies n \ge \Big(\frac{100\,C\rho}{\sigma^{3}}\Big)^{2}.
$$
For an exponential with rate $$\lambda$$: $$\mu = 1/\lambda$$, $$\sigma = 1/\lambda$$, and $$\E|X-\mu|^{3} = 2e^{-1}/\lambda^{3}\cdot(\ldots)$$; computing directly, $$\E[(X-\mu)^{3}] = 2/\lambda^{3}$$ and $$\E|X-\mu|^{3} = \big(2 - 4/e\big)/\lambda^{3}\approx 0.5285/\lambda^{3}$$, so $$\rho/\sigma^{3}\approx 0.53$$ and
$$
n \ge (100\cdot0.4748\cdot0.53)^{2} \approx 634 .
$$
In practice $$n = 30$$ is often adequate for the centre of the distribution; the guarantee is conservative because it is uniform over all $$x$$, including the extreme tails.
::end

::remark{title="Reading Berry–Esseen correctly"}
The bound is uniform in $$x$$, so it controls the tails too — which is why it is conservative. It depends on $$\rho/\sigma^{3}$$, a scale-free measure of skewness and tail weight; heavy tails inflate it. It says nothing about relative error: an absolute error of $$0.01$$ on a tail probability of $$10^{-6}$$ is a hundredfold relative error, which is why the CLT must not be used to estimate very small tail probabilities without care.
::end

::warn{title="Common pitfall"}
Do not apply a continuity correction to a continuous variable, and do not omit it for a lattice variable when accuracy matters. A second trap: the CLT's error is $$O(1/\sqrt n)$$ in *distribution*, so the normal approximation to a quantile has error $$O(1/\sqrt n)$$ in the quantile scale only after accounting for the density — in the far tail, where $$\varphi$$ is tiny, the quantile error can be large. Quantile approximations need the Edgeworth correction.
::end

::exercise{title="Exercise 4.10.1" level="1"}
$$X\sim\Bin(50,0.3)$$. Approximate $$\Prob(X\le 12)$$ with and without continuity correction.
@@hint
$$\mu = 15$$, $$\sigma = \sqrt{10.5}\approx3.240$$.
@@answer
Without: $$\Phi((12-15)/3.240) = \Phi(-0.926) = 0.1772$$. With: $$\Phi((12.5-15)/3.240) = \Phi(-0.772) = 0.2200$$. Exact: $$0.2229$$. The correction is essential here.
::end

::exercise{title="Exercise 4.10.2" level="2"}
Estimate the Berry–Esseen bound for the previous exercise and compare with the actual error.
@@hint
For a Bernoulli sum, $$\rho\approx np(1-p)\cdot(\text{max deviation})\cdot\ldots$$; use the exact third absolute moment of a centred Bernoulli.
@@answer
For a centred Bernoulli($$p$$), $$\E|Y|^{3} = p(1-p)^{3}+(1-p)p^{3} = p(1-p)((1-p)^{2}+p^{2})$$. With $$p=0.3$$: $$0.21\cdot(0.49+0.09) = 0.1218$$ per term, so $$\rho = 50\cdot0.1218 = 6.09$$, $$\sigma^{3} = 10.5^{3/2} = 34.03$$, and the bound is $$0.4748\cdot6.09/(34.03\cdot\sqrt{50}) \approx 0.0193$$. The actual error at $$k=12$$ is about $$0.003$$, comfortably inside the bound.
::end

::exercise{title="Exercise 4.10.3" level="3"}
Show that the Berry–Esseen bound is sharp in rate by considering a Bernoulli sum and computing the error at the point $$x$$ just below a lattice jump.
@@hint
At a jump of the lattice distribution, the distribution function of $$Z_n$$ changes by about $$1/\sqrt n$$ over an interval of length $$1/\sqrt n$$, while $$\Phi$$ changes by about $$\varphi(x)/\sqrt n$$.
@@answer
For $$\Bin(n,1/2)$$ standardised, the atom probabilities near the mean are $$\approx \sqrt{2/(\pi n)}$$, so $$F_n$$ jumps by that amount across a single lattice point, while $$\Phi$$ is continuous. At the point where the jump occurs, the discrepancy is of order $$1/\sqrt n$$ — the same order as the bound, with a constant close to $$\sqrt{2/\pi}/2\approx0.4$$, comparable to the best known constant $$0.4748$$. Hence the rate cannot be improved, and the constant cannot be much smaller.
::end

::ref{book="TB3" sec="Ch. 7, §7.6 (The Central Limit Theorem, with error bounds)"}
::ref{book="TB2" sec="Ch. 9 (CLT; local and non-identically distributed versions)"}
