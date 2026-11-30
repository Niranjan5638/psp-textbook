---
title: Probability Density Functions
order: 3
slug: probability-density-functions
minutes: 55
kind: Theory
blurb: Densities, why a single point has probability zero, the continuous families, and geometric probability.
objectives: Define a density and verify that a candidate function is one. || Compute probabilities as integrals of the density. || Explain why $\Prob(X = x) = 0$ for a continuous variable and why the density is not a probability. || Recognise the uniform, exponential, normal, gamma, beta, chi-square, t and Weibull densities and their parameters.
prereqs: Topic 2.1; integration (including improper integrals and the gamma function).
---

# Densities: probability as area

For a continuous random variable the probability of an interval is the area under a curve:
$$
\Prob(a \le X \le b) = \int_a^{b} f(x)\,\mathrm{d}x.
$$
The function $$f$$ is the density. It is not a probability, and it can exceed one; only its integrals are probabilities.

::def{title="Definition 2.3.1 (Probability density function)"}
A **probability density function** is a Borel function $$f : \mathbb{R}\to[0,\infty)$$ with
$$
\int_{-\infty}^{\infty} f(x)\,\mathrm{d}x = 1.
$$
A random variable $$X$$ has density $$f$$ if $$\Prob(X \in B) = \int_B f(x)\,\mathrm{d}x$$ for every Borel set $$B$$.
::end

::prop{title="Proposition 2.3.2 (Basic consequences)"}
If $$X$$ has density $$f$$ then:

1. $$\Prob(a \le X \le b) = \Prob(a < X < b) = \int_a^b f$$ for $$a<b$$;
2. $$\Prob(X = x) = 0$$ for every $$x$$;
3. the distribution function is $$F(x) = \int_{-\infty}^{x}f(t)\,\mathrm{d}t$$, and $$F' = f$$ at every point of continuity of $$f$$;
4. $$f$$ is not unique: if $$f = g$$ except on a set of Lebesgue measure zero then $$g$$ is also a density for $$X$$.
::end

::proof{title="Proof"}
(1) The four sets differ by the endpoints, each of which is a singleton. By (2) they all have probability zero, so the probabilities of the four intervals agree.

(2) $$\Prob(X = x) = \lim_{n}\Prob(x - 1/n < X \le x) = \lim_n \int_{x-1/n}^{x} f \to 0$$ as $$n\to\infty$$, because the integral of an integrable function over shrinking intervals tends to zero.

(3) $$\Prob(X \le x) = \int_{(-\infty,x]}f$$, and the fundamental theorem of calculus (Lebesgue form) gives $$F' = f$$ almost everywhere.

(4) Two functions differing on a null set have the same integral over every Borel set. $$\blacksquare$$
::end

Property (2) is the sharpest difference from the discrete case, and the one that causes most confusion. It does *not* mean that $$\{X = x\}$$ is impossible — the outcome is some specific number — only that the model assigns it probability zero. Consequently one may not compute probabilities by summing over points when a density is present; one must integrate.

::ex{level="1" title="Example 2.3.3 (Uniform on an interval)"}
$$X \sim \Unif(a,b)$$ has density $$f(x) = 1/(b-a)$$ for $$a \le x \le b$$ and $$0$$ otherwise. Then $$\Prob(c \le X \le d) = (d-c)/(b-a)$$ for $$a \le c < d \le b$$: probability is proportional to length. The distribution function is linear on $$[a,b]$$.
::end

::ex{level="2" title="Example 2.3.4 (A density with a parameter to identify)"}
Let $$f(x) = cx^{2}$$ for $$0 \le x \le 1$$ and $$0$$ elsewhere. Normalisation requires $$c\int_0^1x^2\,\mathrm{d}x = c/3 = 1$$, so $$c = 3$$. Then
$$
\Prob(X > 1/2) = 3\int_{1/2}^{1}x^{2}\,\mathrm{d}x = 3\Big[\frac{x^{3}}{3}\Big]_{1/2}^{1} = 1 - \frac18 = \frac78.
$$
Note $$f(1) = 3 > 1$$: a density may exceed one, and here it does.
::end

# The standard continuous families

As with the discrete families, the full derivations of the moments are in Topic 2.8; here the densities are collected so that the shapes and parameters are recognisable.

::def{title="Definition 2.3.5 (Exponential, gamma, beta)"}
For $$\lambda > 0$$, the **exponential** density is
$$
f(x) = \lambda e^{-\lambda x},\qquad x \ge 0 .
$$
For $$\alpha, \lambda > 0$$, the **gamma** density (shape $$\alpha$$, rate $$\lambda$$) is
$$
f(x) = \frac{\lambda^{\alpha}}{\Gamma(\alpha)}x^{\alpha-1}e^{-\lambda x},\qquad x \ge 0,
\qquad \Gamma(\alpha) = \int_0^\infty t^{\alpha-1}e^{-t}\,\mathrm{d}t .
$$
For $$a, b > 0$$, the **beta** density on $$(0,1)$$ is
$$
f(x) = \frac{1}{B(a,b)}x^{a-1}(1-x)^{b-1},
\qquad B(a,b) = \int_0^1 t^{a-1}(1-t)^{b-1}\,\mathrm{d}t = \frac{\Gamma(a)\Gamma(b)}{\Gamma(a+b)} .
$$
::end

::def{title="Definition 2.3.6 (Normal)"}
$$X \sim \normal(\mu,\sigma^{2})$$ with $$\mu \in \mathbb{R}$$, $$\sigma > 0$$ has density
$$
f(x) = \frac{1}{\sqrt{2\pi\sigma^{2}}}\exp\Big(-\frac{(x-\mu)^{2}}{2\sigma^{2}}\Big),\qquad x \in \mathbb{R}.
$$
The case $$\mu = 0$$, $$\sigma = 1$$ is the **standard normal**, whose distribution function is denoted $$\Phi$$.
::end

::prop{title="Proposition 2.3.7 (The normal density normalises)"}
$$\int_{-\infty}^{\infty}e^{-x^{2}/2}\,\mathrm{d}x = \sqrt{2\pi}$$.
::end

::proof{title="Proof (the polar-coordinates trick)"}
Let $$I = \int_{-\infty}^{\infty}e^{-x^{2}/2}\mathrm{d}x$$. Then
$$
I^{2} = \int_{\mathbb{R}}\int_{\mathbb{R}}e^{-(x^{2}+y^{2})/2}\,\mathrm{d}x\,\mathrm{d}y
= \int_{0}^{2\pi}\!\!\int_{0}^{\infty}e^{-r^{2}/2}r\,\mathrm{d}r\,\mathrm{d}\theta
= 2\pi\Big[-e^{-r^{2}/2}\Big]_{0}^{\infty} = 2\pi,
$$
using polar coordinates $$x = r\cos\theta$$, $$y = r\sin\theta$$ with Jacobian $$r$$. Since $$I>0$$, $$I = \sqrt{2\pi}$$, and the substitution $$x = (t-\mu)/\sigma$$ gives the general case. $$\blacksquare$$
::end

::def{title="Definition 2.3.8 (Chi-square, Student's t, Weibull)"}
- **Chi-square** with $$\nu$$ degrees of freedom: the $$\Gam(\nu/2, 1/2)$$ density,
$$
f(x) = \frac{1}{2^{\nu/2}\Gamma(\nu/2)}x^{\nu/2-1}e^{-x/2},\qquad x \ge 0.
$$
- **Student's t** with $$\nu > 0$$ degrees of freedom:
$$
f(x) = \frac{\Gamma\big(\frac{\nu+1}{2}\big)}{\sqrt{\nu\pi}\,\Gamma\big(\frac{\nu}{2}\big)}\Big(1 + \frac{x^{2}}{\nu}\Big)^{-\frac{\nu+1}{2}},\qquad x \in \mathbb{R}.
$$
- **Weibull** with shape $$k>0$$ and scale $$\lambda>0$$:
$$
f(x) = \frac{k}{\lambda}\Big(\frac{x}{\lambda}\Big)^{k-1}\exp\Big(-\Big(\frac{x}{\lambda}\Big)^{k}\Big),\qquad x \ge 0.
$$
::end

::ex{level="2" title="Example 2.3.9 (Exponential probabilities and the memoryless property)"}
For $$X \sim \Exp(\lambda)$$, $$\Prob(X > x) = e^{-\lambda x}$$, so
$$
\Prob(X > s+t \given X > s) = \frac{\Prob(X > s+t)}{\Prob(X > s)} = \frac{e^{-\lambda(s+t)}}{e^{-\lambda s}} = e^{-\lambda t} = \Prob(X > t).
$$
This is the **memoryless property**, and it characterises the exponential law among continuous distributions. It is the reason the exponential appears as the waiting time in a Poisson process (Module 5) and as the holding time in a continuous-time Markov chain.
::end

::ex{level="3" title="Example 2.3.10 (A density obtained by transformation)"}
Let $$Z \sim \normal(0,1)$$ and $$Y = Z^{2}$$. For $$y > 0$$,
$$
F_Y(y) = \Prob(-\sqrt{y} \le Z \le \sqrt{y}) = 2\Phi(\sqrt{y}) - 1,
$$
so differentiating with the chain rule,
$$
f_Y(y) = 2\varphi(\sqrt{y})\cdot\frac{1}{2\sqrt{y}} = \frac{1}{\sqrt{2\pi y}}e^{-y/2},\qquad y>0 .
$$
This is the $$\chi^{2}_{1}$$ density: the square of a standard normal is chi-square with one degree of freedom. The technique — compute the distribution function of the transformed variable, then differentiate — is developed systematically in Topic 2.7. $$\blacksquare$$
::end

# Geometric probability, revisited

When the sample space is a region and the probability is proportional to area, densities appear without any random variable being named. The general recipe: identify the region $$\Omega$$, normalise area to one, and compute the ratio of the favourable area to the total.

::ex{level="2" title="Example 2.3.11 (Two points on a segment)"}
Two points are chosen independently and uniformly on $$[0,1]$$. What is the probability that they are at distance less than $$1/2$$? The joint density is uniform on the unit square, so
$$
\Prob(|X-Y| < \tfrac12) = 1 - \Prob(|X-Y|\ge \tfrac12) = 1 - 2\cdot\frac{1}{2}\cdot\frac{1}{2}\cdot\frac{1}{2} = 1 - \frac14 = \frac34,
$$
since the region $$\{|x-y|\ge 1/2\}$$ consists of two right triangles of area $$1/8$$ each.
::end

::warn{title="Common pitfall"}
$$f(x) > 1$$ is not an error. The uniform density on $$(0, 0.5)$$ is $$2$$ everywhere. What must hold is $$\int f = 1$$. Conversely, a density can be zero at points where the variable certainly can be — its value at a point carries no probabilistic meaning, only its integrals do.
::end

# Summary and key results

::key{title="Key results of this topic"}
- A density is non-negative and integrates to one; probabilities are integrals over sets.
- $$\Prob(X = x) = 0$$ for every $$x$$; the density is not a probability and need not be below one.
- The distribution function is the integral of the density, and the density is its derivative almost everywhere.
- Uniform, exponential, gamma, beta, normal, chi-square, t and Weibull densities are the standard continuous families.
- The exponential is memoryless, and the square of a standard normal is $$\chi^2_1$$.
::end

::exercise{title="Exercise 2.3.1" level="1"}
$$f(x) = c(1-x^{2})$$ for $$|x| \le 1$$, zero otherwise. Find $$c$$ and $$\Prob(|X| \le 1/2)$$.
@@hint
$$\int_{-1}^{1}(1-x^2)\mathrm{d}x = 4/3$$.
@@answer
$$c = 3/4$$. Then $$\Prob(|X|\le 1/2) = \frac34\int_{-1/2}^{1/2}(1-x^2)\mathrm{d}x = \frac34\big[x - x^3/3\big]_{-1/2}^{1/2} = \frac34\cdot\frac{11}{12} = \frac{11}{16} = 0.6875$$.
::end

::exercise{title="Exercise 2.3.2" level="2"}
Let $$X \sim \Exp(\lambda)$$. Find $$m$$ such that $$\Prob(X \le m) = 1/2$$ (the median) and compare with the mean $$1/\lambda$$.
@@hint
Solve $$1-e^{-\lambda m} = 1/2$$.
@@answer
$$m = \ln 2/\lambda \approx 0.693/\lambda$$, while the mean is $$1/\lambda$$. The median is smaller than the mean because the exponential is right-skewed: a few large values pull the mean up.
::end

::exercise{title="Exercise 2.3.3" level="3"}
Let $$X$$ have density $$f(x) = 2x$$ on $$(0,1)$$. Find the density of $$Y = -\ln X$$ and identify the family.
@@hint
Use $$F_Y(y) = \Prob(-\ln X \le y) = \Prob(X \ge e^{-y})$$.
@@answer
For $$y \ge 0$$, $$F_Y(y) = 1 - F_X(e^{-y}) = 1 - e^{-2y}$$, so $$f_Y(y) = 2e^{-2y}$$: $$Y \sim \Exp(2)$$. In general, if $$X$$ has density $$f$$, then $$-\ln F(X)$$ (with $$F$$ continuous) is standard exponential — the probability integral transform of Exercise 2.1.3.
::end

::ref{book="TB3" sec="Ch. 2, §2.3 (Discrete and continuous random variables); Ch. 5, §5.2 (Some continuous distributions)"}
::ref{book="TB2" sec="Ch. 6, §1 (Densities and distribution functions)"}
