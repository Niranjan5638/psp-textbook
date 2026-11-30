---
title: Moment Generating Functions
order: 8
slug: moment-generating-functions
minutes: 50
kind: Theory
blurb: The mgf, moments from derivatives, uniqueness, sums as products, and when the mgf fails to exist.
objectives: Define the moment generating function and determine where it exists. || Recover moments by differentiation. || Prove that mgfs of independent sums multiply. || Use the mgf to identify distributions and to bound tail probabilities.
prereqs: Topics 3.6–3.7; Taylor series and exponential integrals.
---

# A transform that turns sums into products

The moment generating function converts a distribution into a function of a real variable, in such a way that convolution becomes multiplication. That single property makes it the standard tool for identifying the law of a sum.

::def{title="Definition 3.8.1 (Moment generating function)"}
For a random variable $$X$$, the **moment generating function** (mgf) is
$$
M_X(t) = \E\big[e^{tX}\big],
$$
defined for those real $$t$$ for which the expectation is finite. The set of such $$t$$ always contains $$0$$, and is an interval containing $$0$$.
::end

::prop{title="Proposition 3.8.2 (Where the mgf exists)"}
The set $$\{t : M_X(t)<\infty\}$$ is an interval containing $$0$$. If it contains a neighbourhood of $$0$$, then all moments of $$X$$ are finite and
$$
M_X(t) = \sum_{k\ge0}\frac{t^{k}}{k!}\E[X^{k}]
$$
for $$t$$ in that neighbourhood.
::end

::proof{title="Proof sketch"}
If $$M(t_0)<\infty$$ then for $$|t|\le|t_0|$$, $$e^{tX}\le e^{|t_0||X|}\le e^{t_0X}+e^{-t_0X}$$, so $$M(t)\le M(t_0)+M(-t_0)<\infty$$; the finiteness set is an interval. For the expansion, $$e^{tX} = \sum_k (tX)^{k}/k!$$ and the series is absolutely integrable for $$t$$ small, so expectation and summation may be interchanged (dominated convergence), giving the display. $$\blacksquare$$
::end

::thm{title="Theorem 3.8.3 (Moments by differentiation)"}
If the mgf is finite in a neighbourhood of zero then $$M_X^{(k)}(0) = \E[X^{k}]$$ for every $$k$$.
::end

::proof{title="Proof"}
Differentiating the series term by term $$k$$ times,
$$
M_X^{(k)}(t) = \sum_{j\ge k}\frac{t^{j-k}}{(j-k)!}\E[X^{j}],
$$
and setting $$t=0$$ leaves the single term $$\E[X^{k}]$$. Term-by-term differentiation is justified by uniform convergence of the differentiated series on a neighbourhood of zero, which follows from the moment bounds implied by finiteness of the mgf. $$\blacksquare$$
::end

::ex{level="2" title="Example 3.8.4 (Moments of the exponential from its mgf)"}
For $$X\sim\Exp(\lambda)$$,
$$
M_X(t) = \int_0^\infty e^{tx}\lambda e^{-\lambda x}\mathrm{d}x = \frac{\lambda}{\lambda-t},\qquad t<\lambda .
$$
Then $$M'(t) = \lambda/(\lambda-t)^{2}$$ and $$M'(0) = 1/\lambda = \E X$$; $$M''(t) = 2\lambda/(\lambda-t)^{3}$$ and $$M''(0) = 2/\lambda^{2}$$, so $$\Var X = 2/\lambda^{2}-1/\lambda^{2} = 1/\lambda^{2}$$. Two derivatives replace two integrations by parts.
::end

::thm{title="Theorem 3.8.5 (Sums of independent variables)"}
If $$X_1,\dots,X_n$$ are independent then
$$
M_{X_1+\cdots+X_n}(t) = \prod_{i=1}^{n}M_{X_i}(t),
$$
for all $$t$$ where all the factors are finite.
::end

::proof{title="Proof"}
$$M_{\sum X_i}(t) = \E\big[\prod_i e^{tX_i}\big] = \prod_i\E\big[e^{tX_i}\big]$$ by Theorem 3.3.5 applied to the functions $$g_i(x) = e^{tx}$$, which are independent by Theorem 3.3.7. Independence is exactly what permits the factorisation. $$\blacksquare$$
::end

::ex{level="2" title="Example 3.8.6 (The standard mgfs)"}
$$
\begin{aligned}
&\Bin(n,p): && M(t) = (1-p+pe^{t})^{n}, && t\in\mathbb{R};\\
&\Poi(\lambda): && M(t) = \exp\big(\lambda(e^{t}-1)\big), && t\in\mathbb{R};\\
&\Gam(\alpha,\lambda): && M(t) = \Big(\frac{\lambda}{\lambda-t}\Big)^{\alpha}, && t<\lambda;\\
&\normal(\mu,\sigma^{2}): && M(t) = \exp\big(\mu t + \tfrac12\sigma^{2}t^{2}\big), && t\in\mathbb{R};\\
&\chi^{2}_{\nu}: && M(t) = (1-2t)^{-\nu/2}, && t<1/2 .
\end{aligned}
$$
Each is obtained by evaluating $$\E[e^{tX}]$$ with the relevant pmf or density; the normal case uses completing the square in the exponent.
::end

::proof{title="Derivation for the normal (the pattern to imitate)"}
$$
\E[e^{tZ}] = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}e^{tz - z^{2}/2}\mathrm{d}z
= e^{t^{2}/2}\cdot\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}e^{-(z-t)^{2}/2}\mathrm{d}z = e^{t^{2}/2},
$$
where the substitution $$z - t = u$$ shows the integral equals $$1$$ (it is a normal density integrating to one). For $$X = \mu+\sigma Z$$, use $$M_X(t) = e^{\mu t}M_Z(\sigma t) = \exp(\mu t + \frac12\sigma^{2}t^{2})$$. $$\blacksquare$$
::end

::thm{title="Theorem 3.8.7 (Uniqueness of the mgf)"}
If two random variables have mgfs that are finite and equal on an interval around zero, then they have the same distribution.
::end

::proof{title="Proof sketch"}
On an interval where the mgf is finite, the mgf is analytic and its derivatives at zero are the moments. Equal mgfs therefore give equal moments, and a distribution with a finite mgf in a neighbourhood of zero is determined by its moments (the mgf's Taylor series converges to it, and the distribution is determined by its characteristic function, which is analytic there). The full argument is the standard uniqueness theorem for Laplace transforms of measures. $$\blacksquare$$
::end

::ex{level="3" title="Example 3.8.8 (Identifying a sum, and a limit theorem)"}
Let $$X_i\sim\Poi(\lambda_i)$$ be independent. Then
$$
M_{\sum X_i}(t) = \prod_i\exp\big(\lambda_i(e^{t}-1)\big) = \exp\Big(\big(\textstyle\sum_i\lambda_i\big)(e^{t}-1)\Big),
$$
which is the mgf of $$\Poi(\sum_i\lambda_i)$$; by uniqueness the sum is Poisson with the summed rate. The same device proves the Poisson limit theorem: if $$X_n\sim\Bin(n,\lambda/n)$$ then
$$
M_{X_n}(t) = \Big(1-\frac{\lambda}{n}+\frac{\lambda}{n}e^{t}\Big)^{n} = \Big(1 + \frac{\lambda(e^{t}-1)}{n}\Big)^{n}\longrightarrow \exp\big(\lambda(e^{t}-1)\big),
$$
the Poisson mgf. This is the standard route to limit theorems, and it reappears for the central limit theorem in Topic 4.9.
::end

::ex{level="2" title="Example 3.8.9 (Chernoff's bound)"}
For any $$t>0$$, Markov's inequality applied to $$e^{tX}$$ gives
$$
\Prob(X\ge a) = \Prob(e^{tX}\ge e^{ta}) \le e^{-ta}M_X(t).
$$
Minimising over $$t>0$$ gives the **Chernoff bound**, which is exponentially sharper than Chebyshev in the tails. For $$X\sim\Bin(n,p)$$ with $$a = n(p+\delta)$$ it yields $$\Prob\le \exp(-2n\delta^{2})$$, the Hoeffding bound — the workhorse of concentration inequalities.
::end

::warn{title="Common pitfall"}
The mgf need not exist for any $$t\ne0$$: the Cauchy and log-normal laws have $$M(t) = \infty$$ for every $$t>0$$. For such variables the mgf is useless, and one uses the characteristic function instead (Topic 3.9), which always exists. A second trap: equality of mgfs only implies equality of distributions when both are finite on a neighbourhood of zero.
::end

::exercise{title="Exercise 3.8.1" level="1"}
Find the mgf of a Bernoulli($$p$$) variable and use it to compute the mean and variance.
@@hint
$$M(t) = 1-p+pe^{t}$$.
@@answer
$$M(t) = 1-p+pe^{t}$$; $$M'(0) = p$$; $$M''(0) = p$$, so $$\Var = p - p^{2} = p(1-p)$$.
::end

::exercise{title="Exercise 3.8.2" level="2"}
$$X,Y$$ independent with $$X\sim\Gam(\alpha_1,\lambda)$$, $$Y\sim\Gam(\alpha_2,\lambda)$$. Identify the law of $$X+Y$$ from the mgf.
@@hint
Multiply the two mgfs.
@@answer
$$M_{X+Y}(t) = (\lambda/(\lambda-t))^{\alpha_1+\alpha_2}$$, the mgf of $$\Gam(\alpha_1+\alpha_2,\lambda)$$; by uniqueness, that is the law.
::end

::exercise{title="Exercise 3.8.3" level="3"}
Show that the log-normal distribution has no mgf finite at any $$t>0$$.
@@hint
$$M(t) = \E[e^{tY}]$$ with $$Y = e^{Z}$$, so the integral is $$\int e^{tz}\varphi(z)\mathrm{d}z$$ with $$z$$ replaced by $$e^{z}$$; examine the integrand.
@@answer
$$M(t) = \E[\exp(te^{Z})] = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}\exp(te^{z} - z^{2}/2)\mathrm{d}z$$. As $$z\to+\infty$$ the term $$te^{z}$$ dominates $$z^{2}/2$$ for any $$t>0$$, so the integrand grows super-exponentially and the integral diverges. Hence $$M(t)=\infty$$ for all $$t>0$$: the log-normal has moments of all orders but no mgf, which is why the mgf cannot be used to prove its limit theorems.
::end

::ref{book="TB3" sec="Ch. 3, §3.2 (Generating Functions); Ch. 7, §7.4 (Limiting moment generating functions)"}
::ref{book="TB2" sec="Ch. 4, §1 (Probability generating functions)"}
