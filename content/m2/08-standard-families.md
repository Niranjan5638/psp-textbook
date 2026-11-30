---
title: The Standard Families of Distributions
order: 8
slug: standard-families
minutes: 80
kind: Reference
blurb: Thirteen named distributions with support, pmf or density, CDF, mean, variance, parameters, derivations and applications.
objectives: State the support, pmf or density, mean and variance of each standard family. || Derive the mean and variance of the binomial, geometric, Poisson, exponential, gamma and normal families. || Explain what each parameter controls and give an application. || Trace the relationships among the families (Poisson limit, gamma special cases, t and chi-square constructions).
prereqs: Topics 2.2–2.7.
---

# How to read this topic

Each family below is given in a fixed order: definition and support, pmf or density, distribution function where it is useful, mean, variance, what the parameters mean, how it arises, and where it is used. The derivations that matter are carried out in full rather than quoted, because the techniques — geometric series for discrete sums, the gamma integral for continuous ones, indicators for variances — recur constantly.

A single caution about conventions. Parameterisations differ between books and software: the gamma family is given with a rate $$\lambda$$ here (mean $$\alpha/\lambda$$), while some texts use a scale $$\theta = 1/\lambda$$ (mean $$\alpha\theta$$); the negative binomial counts the trial of the $$r$$-th success here, while others count failures. Each definition below states its convention explicitly, and a reader comparing with another source should check the parameterisation before comparing formulas.

# Discrete families

## Bernoulli and binomial

::def{title="Definition 2.8.1 (Bernoulli, binomial)"}
$$X\sim\Bernoulli(p)$$ takes values in $$\{0,1\}$$ with $$\Prob(X=1)=p$$, $$0\le p\le 1$$. For $$n\in\mathbb{N}$$, $$X\sim\Bin(n,p)$$ takes values in $$\{0,1,\dots,n\}$$ with
$$
p_X(k) = \binom{n}{k}p^{k}(1-p)^{n-k}.
$$
$$\E X = np$$, $$\Var X = np(1-p)$$, and $$F$$ is a step function with jumps at the integers.
::end

::proof{title="Derivation of the mean and variance (indicator method)"}
Write $$X = \sum_{i=1}^{n}X_i$$ with $$X_i$$ independent Bernoulli($$p$$). Since $$X_i^{2} = X_i$$, $$\E[X_i^{2}] = p$$, so $$\Var(X_i) = p - p^{2} = p(1-p)$$. Linearity gives $$\E X = np$$; independence makes the covariances zero, so by Theorem 2.4.8 the variances add: $$\Var X = np(1-p)$$. (The same results follow by direct summation using $$k\binom{n}{k} = n\binom{n-1}{k-1}$$, which is slower but worth doing once.) $$\blacksquare$$
::end

*Parameters.* $$n$$ is the number of independent trials; $$p$$ is the success probability on each. *Applications.* Counts of defectives, of heads, of successes in a fixed number of independent trials; the sampling distribution of a proportion. *Shape.* Symmetric when $$p=1/2$$; right-skewed for small $$p$$.

## Geometric and negative binomial

::def{title="Definition 2.8.2 (Geometric, negative binomial)"}
For $$p\in(0,1]$$ and $$q = 1-p$$, the geometric variable counting the trial of the first success has
$$
p_X(k) = q^{k-1}p,\quad k = 1,2,\dots;\qquad \E X = \frac{1}{p},\quad \Var X = \frac{q}{p^{2}},
$$
and $$F(x) = 1 - q^{\lfloor x\rfloor}$$ for $$x \ge 1$$. The negative binomial counting the trial of the $$r$$-th success has
$$
p_X(k) = \binom{k-1}{r-1}p^{r}q^{k-r},\quad k = r, r+1,\dots;\qquad \E X = \frac{r}{p},\quad \Var X = \frac{rq}{p^{2}}.
$$
::end

::proof{title="Derivation for the geometric"}
$$\E X = \sum_{k\ge1}kq^{k-1}p$$. Use $$\sum_{k\ge1}kq^{k-1} = \frac{\mathrm{d}}{\mathrm{d}q}\sum_{k\ge0}q^{k} = \frac{1}{(1-q)^{2}} = \frac{1}{p^{2}}$$, so $$\E X = p\cdot p^{-2} = 1/p$$. For the second moment, $$\E[X(X-1)] = \sum_k k(k-1)q^{k-1}p = pq\sum_{k\ge2}k(k-1)q^{k-2} = pq\cdot\frac{2}{(1-q)^{3}} = \frac{2q}{p^{2}}$$. Hence $$\E[X^{2}] = \frac{2q}{p^{2}}+\frac1p$$ and
$$
\Var X = \frac{2q}{p^{2}} + \frac{1}{p} - \frac{1}{p^{2}} = \frac{2q + p - 1}{p^{2}} = \frac{q}{p^{2}}. \qquad \blacksquare
$$
::end

*Parameters.* $$p$$ is the per-trial success probability; $$r$$ is the number of successes required. *Memorylessness.* $$\Prob(X > m+n \given X > m) = \Prob(X > n)$$: the geometric is the discrete analogue of the exponential, and the only discrete law with this property. *Applications.* Waiting times in repeated trials, number of items inspected before a failure, the number of customers until the $$r$$-th sale.

## Poisson

::def{title="Definition 2.8.3 (Poisson)"}
$$X\sim\Poi(\lambda)$$, $$\lambda>0$$, has
$$
p_X(k) = e^{-\lambda}\frac{\lambda^{k}}{k!},\quad k = 0,1,2,\dots;\qquad \E X = \lambda,\quad \Var X = \lambda .
$$
::end

::proof{title="Derivation of the mean and variance"}
Using $$k/k! = 1/(k-1)!$$,
$$
\E X = \sum_{k\ge1}k\,e^{-\lambda}\frac{\lambda^{k}}{k!} = \lambda e^{-\lambda}\sum_{k\ge1}\frac{\lambda^{k-1}}{(k-1)!} = \lambda e^{-\lambda}e^{\lambda} = \lambda .
$$
Similarly $$\E[X(X-1)] = \lambda^{2}e^{-\lambda}\sum_{k\ge2}\frac{\lambda^{k-2}}{(k-2)!} = \lambda^{2}$$, so $$\E[X^{2}] = \lambda^{2}+\lambda$$ and $$\Var X = \lambda$$. The mean and variance coincide, a signature of the family. $$\blacksquare$$
::end

*Parameters.* $$\lambda$$ is both the mean count and the mean rate per unit time when the variable counts events in an interval. *How it arises.* As the limit of $$\Bin(n,\lambda/n)$$ (Example 2.2.8); as the count of events in a Poisson process (Topic 5.8); as the sum of independent Poisson variables (Topic 3.6). *Applications.* Counts of arrivals, radioactive decays, typos per page, insurance claims per year.

::remark{title="Poisson is not a good fit when the variance exceeds the mean"}
Real count data often show variance greater than the mean ("overdispersion"), which the Poisson cannot represent. The negative binomial has variance $$rq/p^{2} = \mu + \mu^{2}/r > \mu$$ and is the standard alternative. Recognising this is part of using the family correctly.
::end

# Continuous families

## Uniform

::def{title="Definition 2.8.4 (Uniform)"}
$$X\sim\Unif(a,b)$$, $$a<b$$, has
$$
f(x) = \frac{1}{b-a}\ \ (a<x<b),\qquad F(x) = \frac{x-a}{b-a},\qquad \E X = \frac{a+b}{2},\qquad \Var X = \frac{(b-a)^{2}}{12}.
$$
::end

::proof{title="Derivation of the variance"}
$$\E[X^{2}] = \frac{1}{b-a}\int_a^b x^{2}\mathrm{d}x = \frac{b^{3}-a^{3}}{3(b-a)} = \frac{a^{2}+ab+b^{2}}{3}$$. Subtracting $$(\E X)^{2} = (a+b)^{2}/4$$,
$$
\Var X = \frac{4(a^{2}+ab+b^{2}) - 3(a^{2}+2ab+b^{2})}{12} = \frac{(b-a)^{2}}{12}. \qquad \blacksquare
$$
::end

*Applications.* Modelling ignorance on a bounded range; the source of randomness in simulation (Theorem 2.6.7); the distribution of a rounded measurement's error.

## Exponential

::def{title="Definition 2.8.5 (Exponential)"}
$$X\sim\Exp(\lambda)$$, $$\lambda>0$$, has
$$
f(x) = \lambda e^{-\lambda x}\ (x>0),\qquad F(x) = 1-e^{-\lambda x},\qquad \E X = \frac{1}{\lambda},\qquad \Var X = \frac{1}{\lambda^{2}} .
$$
::end

::proof{title="Derivation"}
$$\E X = \int_0^\infty x\lambda e^{-\lambda x}\mathrm{d}x$$; integrate by parts with $$u = x$$, $$\mathrm{d}v = \lambda e^{-\lambda x}\mathrm{d}x$$, so $$v = -e^{-\lambda x}$$:
$$
\E X = \big[-xe^{-\lambda x}\big]_0^\infty + \int_0^\infty e^{-\lambda x}\mathrm{d}x = 0 + \frac{1}{\lambda}.
$$
Similarly $$\E[X^{2}] = 2/\lambda^{2}$$ (integrate by parts twice), so $$\Var X = 2/\lambda^{2} - 1/\lambda^{2} = 1/\lambda^{2}$$. $$\blacksquare$$
::end

*Parameters.* $$\lambda$$ is the rate: events per unit time, hence mean waiting time $$1/\lambda$$. *Key property.* Memorylessness (Example 2.3.9). *Applications.* Lifetimes of components without ageing, inter-arrival times in a Poisson process, service times in simple queueing models.

## Gamma

::def{title="Definition 2.8.6 (Gamma)"}
For shape $$\alpha>0$$ and rate $$\lambda>0$$,
$$
f(x) = \frac{\lambda^{\alpha}}{\Gamma(\alpha)}x^{\alpha-1}e^{-\lambda x}\ (x>0),\qquad \E X = \frac{\alpha}{\lambda},\qquad \Var X = \frac{\alpha}{\lambda^{2}} .
$$
The distribution function has no elementary closed form for general $$\alpha$$; for integer $$\alpha$$ it is $$F(x) = 1 - e^{-\lambda x}\sum_{j=0}^{\alpha-1}(\lambda x)^{j}/j!$$ (the Erlang form).
::end

::proof{title="Derivation of the moments (gamma integral)"}
$$\E[X^{k}] = \frac{\lambda^{\alpha}}{\Gamma(\alpha)}\int_0^\infty x^{k+\alpha-1}e^{-\lambda x}\mathrm{d}x$$. Substitute $$t = \lambda x$$:
$$
\int_0^\infty x^{k+\alpha-1}e^{-\lambda x}\mathrm{d}x = \lambda^{-(k+\alpha)}\int_0^\infty t^{k+\alpha-1}e^{-t}\mathrm{d}t = \lambda^{-(k+\alpha)}\Gamma(k+\alpha).
$$
Hence $$\E[X^{k}] = \lambda^{-k}\Gamma(\alpha+k)/\Gamma(\alpha)$$. For $$k=1$$: $$\E X = \alpha/\lambda$$. For $$k=2$$: $$\E[X^{2}] = \alpha(\alpha+1)/\lambda^{2}$$, so $$\Var X = \alpha/\lambda^{2}$$. $$\blacksquare$$
::end

*Parameters.* $$\alpha$$ is a shape parameter (number of "stages" in an Erlang model); $$\lambda$$ is the rate. *Special cases.* $$\alpha=1$$ gives the exponential; $$\alpha = \nu/2$$, $$\lambda = 1/2$$ gives the chi-square with $$\nu$$ degrees of freedom. *Applications.* Sums of independent exponential waiting times, rainfall totals, insurance claim sizes, Bayesian models for rates.

## Beta

::def{title="Definition 2.8.7 (Beta)"}
For $$a,b>0$$,
$$
f(x) = \frac{1}{B(a,b)}x^{a-1}(1-x)^{b-1}\ (0<x<1),\qquad \E X = \frac{a}{a+b},\qquad \Var X = \frac{ab}{(a+b)^{2}(a+b+1)} .
$$
::end

::proof{title="Derivation of the mean"}
$$\E X = \frac{1}{B(a,b)}\int_0^1 x^{a}(1-x)^{b-1}\mathrm{d}x = \frac{B(a+1,b)}{B(a,b)} = \frac{\Gamma(a+1)\Gamma(a+b)}{\Gamma(a)\Gamma(a+b+1)} = \frac{a}{a+b},$$
using $$B(a,b) = \Gamma(a)\Gamma(b)/\Gamma(a+b)$$ and $$\Gamma(a+1) = a\Gamma(a)$$. A second application gives $$\E[X^{2}] = \frac{a(a+1)}{(a+b)(a+b+1)}$$, from which the variance follows by simplification. $$\blacksquare$$
::end

*Parameters.* $$a$$ and $$b$$ control the concentration near 0 and near 1; $$a=b=1$$ is uniform, $$a=b$$ is symmetric. *Applications.* Modelling proportions and probabilities; the conjugate prior for a binomial probability, so that a $$\Beta(a,b)$$ prior updated by $$k$$ successes in $$n$$ trials gives $$\Beta(a+k, b+n-k)$$.

## Normal

::def{title="Definition 2.8.8 (Normal)"}
$$X\sim\normal(\mu,\sigma^{2})$$ has the density of Definition 2.3.6, with
$$
\E X = \mu,\qquad \Var X = \sigma^{2},\qquad F(x) = \Phi\Big(\frac{x-\mu}{\sigma}\Big).
$$
::end

::proof{title="Derivation of the moments"}
Work with $$Z\sim\normal(0,1)$$; the general case follows by $$X = \mu+\sigma Z$$ and Theorem 2.4.7. Then
$$
\E Z = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}x e^{-x^{2}/2}\mathrm{d}x = 0
$$
because the integrand is odd and integrable (substitute $$u = x^{2}/2$$). For the variance,
$$
\E[Z^{2}] = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}x^{2}e^{-x^{2}/2}\mathrm{d}x .
$$
Integrate by parts with $$u = x$$, $$\mathrm{d}v = xe^{-x^{2}/2}\mathrm{d}x$$, $$v = -e^{-x^{2}/2}$$:
$$
\E[Z^{2}] = \frac{1}{\sqrt{2\pi}}\Big(\big[-xe^{-x^{2}/2}\big]_{-\infty}^{\infty} + \int_{-\infty}^{\infty}e^{-x^{2}/2}\mathrm{d}x\Big) = 0 + 1 = 1,
$$
the boundary term vanishing because $$xe^{-x^{2}/2}\to0$$, and the remaining integral being $$\sqrt{2\pi}$$ by Proposition 2.3.7. Hence $$\Var Z = 1$$ and, by scaling, $$\Var X = \sigma^{2}$$. $$\blacksquare$$
::end

*Parameters.* $$\mu$$ is a location parameter (the mean, median and mode all coincide at $$\mu$$); $$\sigma$$ is a scale parameter (the standard deviation). *Why it is everywhere.* The central limit theorem (Topic 4.9): sums of many small independent effects are approximately normal. *Applications.* Measurement error, heights, financial returns over short horizons, the sampling distribution of means.

## Chi-square

::def{title="Definition 2.8.9 (Chi-square)"}
For $$\nu>0$$ degrees of freedom, $$\chi^{2}_{\nu}$$ is the $$\Gam(\nu/2, 1/2)$$ law:
$$
f(x) = \frac{1}{2^{\nu/2}\Gamma(\nu/2)}x^{\nu/2-1}e^{-x/2}\ (x>0),\qquad \E X = \nu,\qquad \Var X = 2\nu .
$$
::end

::proof{title="Derivation"}
Apply the gamma formulas with $$\alpha = \nu/2$$, $$\lambda = 1/2$$: $$\E X = \alpha/\lambda = \nu$$ and $$\Var X = \alpha/\lambda^{2} = 2\nu$$. *Construction.* If $$Z_1,\dots,Z_\nu$$ are independent standard normals then $$\sum_i Z_i^{2}\sim\chi^{2}_{\nu}$$: this is the sum of $$\nu$$ independent $$\chi^{2}_{1}$$ variables, and gamma variables with a common rate add in their shape parameters (Topic 3.6). $$\blacksquare$$
::end

*Applications.* Goodness-of-fit and independence tests; the sampling distribution of the sample variance under normality; confidence intervals for a normal variance.

## Student's t

::def{title="Definition 2.8.10 (Student's t)"}
Let $$Z\sim\normal(0,1)$$ and $$V\sim\chi^{2}_{\nu}$$ be independent. Then
$$
T = \frac{Z}{\sqrt{V/\nu}}
$$
has the **t distribution** with $$\nu$$ degrees of freedom, density as in Definition 2.3.8, with $$\E T = 0$$ for $$\nu>1$$ (undefined for $$\nu=1$$) and $$\Var T = \nu/(\nu-2)$$ for $$\nu>2$$ (infinite for $$1<\nu\le2$$).
::end

::proof{title="Derivation of the density (sketch, with the algebra shown)"}
The joint density of $$(Z,V)$$ is $$\varphi(z)f_V(v)$$. The transformation $$(z,v)\mapsto (t,w)$$ with $$t = z/\sqrt{v/\nu}$$, $$w = v$$ has Jacobian $$\sqrt{w/\nu}$$, so
$$
f_T(t) = \int_0^\infty \varphi\big(t\sqrt{w/\nu}\big)f_V(w)\sqrt{w/\nu}\,\mathrm{d}w .
$$
Substituting $$\varphi$$ and $$f_V$$ and collecting powers of $$w$$ gives an integrand proportional to $$w^{(\nu+1)/2-1}e^{-\frac{w}{2}(1+t^{2}/\nu)}$$, which is a gamma integral; evaluating it yields
$$
f_T(t) = \frac{\Gamma\big(\frac{\nu+1}{2}\big)}{\sqrt{\nu\pi}\,\Gamma\big(\frac{\nu}{2}\big)}\Big(1+\frac{t^{2}}{\nu}\Big)^{-\frac{\nu+1}{2}} . \qquad \blacksquare
$$
::end

*Why it matters.* When the population standard deviation is unknown and estimated from a normal sample, the standardised mean has a $$t$$ distribution, not a normal one. As $$\nu\to\infty$$, $$T\to\normal(0,1)$$: the heavy tails are a small-sample correction. *Applications.* Confidence intervals and tests for a normal mean with unknown variance; robust-ish modelling of heavy-tailed data.

## Weibull

::def{title="Definition 2.8.11 (Weibull)"}
For shape $$k>0$$ and scale $$\lambda>0$$,
$$
f(x) = \frac{k}{\lambda}\Big(\frac{x}{\lambda}\Big)^{k-1}e^{-(x/\lambda)^{k}}\ (x>0),\qquad F(x) = 1 - e^{-(x/\lambda)^{k}},
$$
$$
\E X = \lambda\,\Gamma\Big(1+\frac{1}{k}\Big),\qquad \Var X = \lambda^{2}\Big[\Gamma\Big(1+\frac{2}{k}\Big) - \Gamma\Big(1+\frac{1}{k}\Big)^{2}\Big].
$$
::end

::proof{title="Derivation of the moments"}
Substitute $$u = (x/\lambda)^{k}$$, so $$x = \lambda u^{1/k}$$ and $$\mathrm{d}x = \frac{\lambda}{k}u^{1/k-1}\mathrm{d}u$$:
$$
\E[X^{m}] = \int_0^\infty x^{m}\frac{k}{\lambda}\Big(\frac{x}{\lambda}\Big)^{k-1}e^{-(x/\lambda)^{k}}\mathrm{d}x = \lambda^{m}\int_0^\infty u^{m/k}e^{-u}\,\mathrm{d}u = \lambda^{m}\Gamma\Big(1+\frac{m}{k}\Big),
$$
which gives both formulas on setting $$m=1,2$$. $$\blacksquare$$
::end

*Parameters.* $$k$$ is the shape (failure-rate behaviour): $$k<1$$ means a decreasing hazard (infant mortality), $$k=1$$ a constant hazard (the exponential, with $$\lambda$$ the mean), $$k>1$$ an increasing hazard (wear-out). *Applications.* Component lifetimes, wind speeds, material strength — anywhere the exponential's constant hazard is unrealistic.

# The families at a glance

| Family | Type | Support | Mean | Variance | Parameter reading |
| --- | --- | --- | --- | --- | --- |
| Bernoulli($$p$$) | discrete | $$\{0,1\}$$ | $$p$$ | $$p(1-p)$$ | success probability |
| Binomial($$n,p$$) | discrete | $$\{0,\dots,n\}$$ | $$np$$ | $$np(1-p)$$ | trials; success probability |
| Geometric($$p$$) | discrete | $$\{1,2,\dots\}$$ | $$1/p$$ | $$(1-p)/p^{2}$$ | success probability |
| Neg. binomial($$r,p$$) | discrete | $$\{r,r+1,\dots\}$$ | $$r/p$$ | $$r(1-p)/p^{2}$$ | successes needed; probability |
| Poisson($$\lambda$$) | discrete | $$\{0,1,\dots\}$$ | $$\lambda$$ | $$\lambda$$ | rate / mean count |
| Uniform($$a,b$$) | continuous | $$(a,b)$$ | $$(a+b)/2$$ | $$(b-a)^{2}/12$$ | endpoints |
| Exponential($$\lambda$$) | continuous | $$(0,\infty)$$ | $$1/\lambda$$ | $$1/\lambda^{2}$$ | rate |
| Gamma($$\alpha,\lambda$$) | continuous | $$(0,\infty)$$ | $$\alpha/\lambda$$ | $$\alpha/\lambda^{2}$$ | shape; rate |
| Beta($$a,b$$) | continuous | $$(0,1)$$ | $$a/(a+b)$$ | $$ab/[(a+b)^2(a+b+1)]$$ | concentration at 0 and 1 |
| Normal($$\mu,\sigma^{2}$$) | continuous | $$\mathbb{R}$$ | $$\mu$$ | $$\sigma^{2}$$ | location; scale |
| Chi-square($$\nu$$) | continuous | $$(0,\infty)$$ | $$\nu$$ | $$2\nu$$ | degrees of freedom |
| t($$\nu$$) | continuous | $$\mathbb{R}$$ | $$0$$ $$(\nu>1)$$ | $$\nu/(\nu-2)$$ $$(\nu>2)$$ | degrees of freedom |
| Weibull($$k,\lambda$$) | continuous | $$(0,\infty)$$ | $$\lambda\Gamma(1+1/k)$$ | see above | shape; scale |

# Relationships among the families

::key{title="The links worth memorising"}
- $$\Bin(1,p) = \Bernoulli(p)$$; $$\Bin(n,p)$$ is a sum of $$n$$ independent Bernoulli($$p$$).
- $$\Bin(n,\lambda/n)\to\Poi(\lambda)$$ as $$n\to\infty$$ (Example 2.2.8).
- $$\Poi(\lambda_1)+\Poi(\lambda_2) = \Poi(\lambda_1+\lambda_2)$$ for independent summands.
- $$\Geom(p)$$ is the discrete analogue of $$\Exp(\lambda)$$: both are memoryless.
- $$\Exp(\lambda) = \Gam(1,\lambda)$$; a sum of $$n$$ independent $$\Exp(\lambda)$$ is $$\Gam(n,\lambda)$$.
- $$\chi^{2}_{\nu} = \Gam(\nu/2, 1/2)$$; $$\chi^{2}_{1}$$ is the square of a standard normal.
- $$t_{\nu}\to\normal(0,1)$$ as $$\nu\to\infty$$; $$t_{1}$$ is the Cauchy law, with no mean.
- $$\Weib(1,\lambda) = \Exp(1/\lambda)$$.
- $$\normal(\mu,\sigma^{2})$$ is closed under affine maps; the sum of independent normals is normal.
::end

::warn{title="Common pitfall"}
Do not assume a distribution is determined by its mean and variance. Many families share a mean and variance and differ elsewhere: the normal, the t with large $$\nu$$, and a symmetric two-point distribution can be matched in the first two moments but have very different tail behaviour. Conversely, a histogram that "looks normal" says nothing about the tails, which is precisely where the differences matter.
::end

::exercise{title="Exercise 2.8.1" level="1"}
$$X\sim\Poi(3)$$. Find $$\Prob(X=0)$$, $$\Prob(X\le2)$$ and the standard deviation.
@@hint
$$e^{-3}\approx0.0498$$.
@@answer
$$\Prob(X=0) = e^{-3}\approx0.0498$$; $$\Prob(X\le2) = e^{-3}(1+3+4.5) = 8.5e^{-3}\approx0.4232$$; sd $$= \sqrt3\approx1.732$$.
::end

::exercise{title="Exercise 2.8.2" level="2"}
A component's lifetime is Weibull with $$k=2$$, $$\lambda=1000$$ hours. Find the probability it lasts beyond 1500 hours and the mean lifetime.
@@hint
$$F(x) = 1-e^{-(x/\lambda)^{k}}$$; mean $$= \lambda\Gamma(1+1/k)$$.
@@answer
$$\Prob(X>1500) = e^{-(1.5)^{2}} = e^{-2.25}\approx0.1054$$. Mean $$= 1000\,\Gamma(1.5) = 1000\cdot\frac{\sqrt\pi}{2}\approx886.2$$ hours.
::end

::exercise{title="Exercise 2.8.3" level="3"}
Let $$X_1,\dots,X_n$$ be i.i.d. $$\Exp(\lambda)$$. Show that $$2\lambda\sum_i X_i\sim\chi^{2}_{2n}$$, and use this to construct a $$95\%$$ confidence interval for $$\lambda$$.
@@hint
$$\sum_i X_i\sim\Gam(n,\lambda)$$; apply the gamma-to-chi-square conversion.
@@answer
$$\sum_i X_i\sim\Gam(n,\lambda)$$, and $$2\lambda\sum_i X_i\sim\Gam(n,1/2) = \chi^{2}_{2n}$$. Let $$c_1,c_2$$ be the $$2.5\%$$ and $$97.5\%$$ quantiles of $$\chi^{2}_{2n}$$. Then
$$
\Prob\Big(c_1 \le 2\lambda\sum_i X_i \le c_2\Big) = 0.95
\implies
\lambda \in \Big[\frac{c_1}{2\sum_i X_i},\ \frac{c_2}{2\sum_i X_i}\Big]
$$
with probability $$0.95$$. Note the interval is exact, not approximate, because the pivot $$2\lambda\sum X_i$$ has a known distribution.
::end

::ref{book="TB3" sec="Ch. 5, §5.1 (Some discrete distributions), §5.2 (Some continuous distributions), §5.3 (Bivariate and multivariate normal)"}
::ref{book="TB4" sec="Ch. 4, Special Probability Distributions (all families, with worked problems)"}
::ref{book="TB2" sec="Ch. 3, §4 (Discrete distributions); Ch. 6 (Continuous distributions)"}
