---
title: Transformation of Random Variables
order: 7
slug: transformation-of-random-variables
minutes: 55
kind: Techniques
blurb: The monotone density formula, the distribution-function method, non-monotone maps and extremes.
objectives: Derive the density of a strictly monotone transformation. || Use the distribution-function method for non-monotone transformations. || Handle discrete transformations and mixed cases. || Derive the distributions of maxima and minima of independent variables.
prereqs: Topics 2.3, 2.5 and 2.6.
---

# Why transformations need care

Given $$X$$ with a known distribution, what is the distribution of $$Y = g(X)$$? The temptation is to write $$f_Y(y) = f_X(g^{-1}(y))$$. That is wrong in general: it omits a derivative factor and fails entirely when $$g$$ is not one-to-one. The reliable method is always the same — compute $$F_Y$$, then differentiate — and the formulas are shortcuts that follow from it.

::thm{title="Theorem 2.7.1 (Monotone transformation)"}
Let $$X$$ have density $$f_X$$ on an interval, and let $$g$$ be continuously differentiable and strictly monotone on that interval, with inverse $$h = g^{-1}$$. Then $$Y = g(X)$$ has density
$$
f_Y(y) = f_X\big(h(y)\big)\,\big|h'(y)\big|
$$
on the image of $$g$$, and zero outside it.
::end

::proof{title="Proof"}
Suppose $$g$$ is strictly increasing. Then
$$
F_Y(y) = \Prob(g(X)\le y) = \Prob(X \le h(y)) = F_X(h(y)).
$$
Differentiating by the chain rule, $$f_Y(y) = f_X(h(y))h'(y)$$, and $$h'(y)>0$$ so the absolute value is redundant. If $$g$$ is strictly decreasing, $$\{g(X)\le y\} = \{X \ge h(y)\}$$, so
$$
F_Y(y) = 1 - F_X(h(y)),\qquad f_Y(y) = -f_X(h(y))h'(y) = f_X(h(y))\,|h'(y)|,
$$
since $$h' < 0$$. Both cases give the stated formula. $$\blacksquare$$
::end

::ex{level="2" title="Example 2.7.2 (Linear transformation of a normal)"}
Let $$X \sim \normal(\mu,\sigma^{2})$$ and $$Y = aX + b$$ with $$a \ne 0$$. Here $$h(y) = (y-b)/a$$ and $$|h'(y)| = 1/|a|$$, so
$$
f_Y(y) = \frac{1}{|a|}\cdot\frac{1}{\sqrt{2\pi\sigma^{2}}}\exp\Big(-\frac{((y-b)/a - \mu)^{2}}{2\sigma^{2}}\Big)
= \frac{1}{\sqrt{2\pi a^{2}\sigma^{2}}}\exp\Big(-\frac{(y - (a\mu+b))^{2}}{2a^{2}\sigma^{2}}\Big).
$$
Hence $$Y\sim\normal(a\mu+b, a^{2}\sigma^{2})$$: the normal family is closed under affine maps. In particular standardising, $$Z = (X-\mu)/\sigma \sim \normal(0,1)$$, is the most-used transformation in statistics.
::end

::ex{level="2" title="Example 2.7.3 (Log-normal)"}
Let $$Z\sim\normal(0,1)$$ and $$Y = e^{Z}$$. With $$h(y) = \ln y$$ and $$h'(y) = 1/y$$ for $$y>0$$,
$$
f_Y(y) = \frac{1}{y\sqrt{2\pi}}\exp\Big(-\frac{(\ln y)^{2}}{2}\Big),\qquad y>0 .
$$
This is the **log-normal** density. It is the standard model for quantities that are products of many small multiplicative factors — incomes, prices, particle sizes — for the same reason the normal is the model for sums. Note that $$\E[Y] = e^{1/2}$$ while the median is $$1$$: the mean sits above the median because of the right skew.
::end

# Non-monotone transformations

When $$g$$ is not one-to-one, the monotone formula must be applied piece by piece and the pieces added.

::ex{level="3" title="Example 2.7.4 (The square of a normal, done both ways)"}
Let $$Z\sim\normal(0,1)$$ and $$Y = Z^{2}$$. *Distribution-function method:* for $$y>0$$,
$$
F_Y(y) = \Prob(-\sqrt{y}\le Z \le \sqrt{y}) = 2\Phi(\sqrt{y}) - 1,
$$
so differentiating,
$$
f_Y(y) = 2\varphi(\sqrt{y})\cdot\frac{1}{2\sqrt{y}} = \frac{1}{\sqrt{2\pi y}}e^{-y/2},\qquad y>0.
$$
*Piecewise monotone method:* on $$(-\infty,0)$$ the map is decreasing with inverse $$h_1(y) = -\sqrt{y}$$, and on $$(0,\infty)$$ increasing with $$h_2(y) = \sqrt{y}$$. Each branch contributes $$f_Z(h_i(y))|h_i'(y)| = \varphi(\sqrt{y})/(2\sqrt{y})$$, and the two contributions add, giving the same answer. The two methods must always agree; if they do not, an interval has been missed or double-counted.
::end

::ex{level="2" title="Example 2.7.5 (A density that is not recovered by the naive formula)"}
Let $$X\sim\Unif(-1,1)$$ and $$Y = |X|$$. Then $$F_Y(y) = y$$ for $$0\le y\le 1$$, so $$Y\sim\Unif(0,1)$$. The naive formula $$f_Y(y) = f_X(y)$$ would give the constant $$1/2$$ on $$(0,1)$$, which does not integrate to one — a sign that the map is two-to-one and both branches must be counted. Adding the two branches, each contributing $$1/2$$, gives $$1$$.
::end

# Extremes

::thm{title="Theorem 2.7.6 (Maximum and minimum of independent variables)"}
Let $$X_1,\dots,X_n$$ be independent with distribution functions $$F_i$$. Then
$$
F_{\max}(x) = \prod_{i=1}^{n}F_i(x), \qquad
F_{\min}(x) = 1 - \prod_{i=1}^{n}\big(1 - F_i(x)\big).
$$
If the variables are also identically distributed with common $$F$$, these become $$F(x)^{n}$$ and $$1-(1-F(x))^{n}$$.
::end

::proof{title="Proof"}
$$\{\max_i X_i \le x\} = \bigcap_i\{X_i\le x\}$$, and independence factorises the probability. For the minimum, $$\{\min_i X_i > x\} = \bigcap_i \{X_i > x\}$$, whose probability is $$\prod_i(1-F_i(x))$$; take complements. $$\blacksquare$$
::end

::ex{level="3" title="Example 2.7.7 (Largest of $n$ uniforms, and its density)"}
Let $$X_1,\dots,X_n$$ be i.i.d. $$\Unif(0,1)$$ and $$M = \max_i X_i$$. Then $$F_M(x) = x^{n}$$ on $$(0,1)$$, so $$f_M(x) = nx^{n-1}$$ and
$$
\E[M] = \int_0^1 x\,nx^{n-1}\mathrm{d}x = \frac{n}{n+1}.
$$
The maximum creeps towards 1 as $$n$$ grows, and $$n(1-M)$$ converges in distribution to an exponential — the simplest instance of extreme-value theory. For the minimum, $$F_m(x) = 1-(1-x)^n$$ and $$\E[m] = 1/(n+1)$$.
::end

# Discrete transformations

::prop{title="Proposition 2.7.8 (Monotone map of a discrete variable)"}
If $$X$$ is discrete and $$g$$ is strictly monotone on the support of $$X$$, then $$Y = g(X)$$ is discrete with $$p_Y(g(x)) = p_X(x)$$. If $$g$$ is not injective, merge the preimages: $$p_Y(y) = \sum_{x:g(x)=y}p_X(x)$$.
::end

::proof{title="Proof"}
Injectivity makes $$\{Y = g(x)\} = \{X = x\}$$, giving the first claim; the general case is Proposition 2.2.9. $$\blacksquare$$
::end

::ex{level="1" title="Example 2.7.9 (A transformation with a merge)"}
Let $$X\sim\Bin(2,1/2)$$, so $$\Prob(X=k) = 1/4,1/2,1/4$$ for $$k=0,1,2$$. Put $$Y = (X-1)^{2}$$. Then $$Y=0$$ when $$X=1$$ (probability $$1/2$$) and $$Y=1$$ when $$X=0$$ or $$X=2$$ (probability $$1/4+1/4 = 1/2$$). Merging is essential: $$p_Y(1) = 1/2$$, not $$1/4$$.
::end

::warn{title="Common pitfall"}
The factor $$|h'(y)|$$ is a *density* factor, and forgetting it is the commonest error. A useful check: the answer must integrate to one over the image of $$g$$. A second check is dimensional: if $$X$$ has units and $$Y = X^{2}$$, the density of $$Y$$ must have units inverse to $$Y$$, which only the derivative supplies.
::end

# Summary and key results

::key{title="Key results of this topic"}
- Monotone $$g$$: $$f_Y(y) = f_X(h(y))|h'(y)|$$ with $$h = g^{-1}$$.
- Non-monotone $$g$$: split into monotone branches, transform each, add.
- The distribution-function method (compute $$F_Y$$, differentiate) always works.
- Affine maps preserve normality; exponentiating a normal gives a log-normal.
- Extremes: $$F_{\max} = \prod F_i$$, $$F_{\min} = 1-\prod(1-F_i)$$.
::end

::exercise{title="Exercise 2.7.1" level="1"}
$$X\sim\Unif(0,1)$$ and $$Y = -2\ln X$$. Find the density of $$Y$$.
@@hint
$$h(y) = e^{-y/2}$$, $$|h'| = \tfrac12 e^{-y/2}$$; or compute $$F_Y$$.
@@answer
$$F_Y(y) = \Prob(X \ge e^{-y/2}) = 1 - e^{-y/2}$$ for $$y>0$$, so $$f_Y(y) = \tfrac12 e^{-y/2}$$: exponential with rate $$1/2$$.
::end

::exercise{title="Exercise 2.7.2" level="2"}
$$X$$ has density $$f_X(x) = 2x$$ on $$(0,1)$$. Find the density of $$Y = X^{2}$$.
@@hint
$$h(y) = \sqrt{y}$$, $$h'(y) = 1/(2\sqrt{y})$$.
@@answer
$$f_Y(y) = 2\sqrt{y}\cdot\frac{1}{2\sqrt{y}} = 1$$ on $$(0,1)$$: uniform. (Check: $$F_Y(y) = F_X(\sqrt y) = y$$.)
::end

::exercise{title="Exercise 2.7.3" level="3"}
Let $$X_1,\dots,X_n$$ be i.i.d. $$\Exp(\lambda)$$. Find the distribution of $$M_n = \max_i X_i$$ and show that $$\lambda M_n - \ln n$$ converges in distribution to a Gumbel variable.
@@hint
$$F_M(x) = (1-e^{-\lambda x})^n$$; compute $$\Prob(\lambda M_n - \ln n \le y)$$.
@@answer
$$F_M(x) = (1-e^{-\lambda x})^n$$. Put $$y$$ fixed and $$x = (y+\ln n)/\lambda$$:
$$
\Prob(\lambda M_n - \ln n \le y) = \Big(1 - e^{-(y+\ln n)}\Big)^{n} = \Big(1 - \frac{e^{-y}}{n}\Big)^{n} \to \exp(-e^{-y}),
$$
the Gumbel distribution function. The maximum of $$n$$ exponentials grows like $$(\ln n)/\lambda$$, and the fluctuation around that level has a Gumbel law.
::end

::ref{book="TB3" sec="Ch. 2, §2.4 (Functions of a random variable)"}
::ref{book="TB4" sec="Ch. 2 (Change of variable for random variables)"}
