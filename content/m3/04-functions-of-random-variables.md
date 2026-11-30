---
title: Functions of Random Variables
order: 4
slug: functions-of-random-variables
minutes: 50
kind: Techniques
blurb: The distribution of a function of a vector: the distribution-function method, sums, products, ratios, maxima and minima.
objectives: Find the distribution of $g(X,Y)$ by the distribution-function method. || Derive the densities of sums, products, quotients and extremes. || Handle two-to-one maps and their Jacobian bookkeeping. || Check every derived density by normalisation.
prereqs: Topics 3.1–3.3; Topic 2.7.
---

# The universal method

For a single variable the safe method was: compute $$F_Y$$, then differentiate. For a vector the method is the same, with the extra step of integrating a joint density over a region:
$$
F_Y(y) = \Prob(g(\mathbf{X})\le y) = \int_{\{\mathbf{x}\,:\,g(\mathbf{x})\le y\}} f_{\mathbf{X}}(\mathbf{x})\,\mathrm{d}\mathbf{x}.
$$
The region is usually described by an inequality, and the work is in setting up the limits. Two auxiliary devices — the **dummy-variable trick** and the **Jacobian formula** (Topic 3.5) — are shortcuts that follow from this method.

::thm{title="Theorem 3.4.1 (Density of a sum of two continuous variables)"}
If $$(X,Y)$$ has joint density $$f$$ then $$Z = X+Y$$ has density
$$
f_Z(z) = \int_{-\infty}^{\infty}f(x, z-x)\,\mathrm{d}x = \int_{-\infty}^{\infty}f(z-y,y)\,\mathrm{d}y .
$$
If $$X$$ and $$Y$$ are independent this is the **convolution** $$f_Z = f_X * f_Y$$.
::end

::proof{title="Proof"}
$$F_Z(z) = \Prob(X+Y\le z) = \iint_{\{x+y\le z\}}f(x,y)\,\mathrm{d}x\,\mathrm{d}y = \int_{-\infty}^{\infty}\!\!\int_{-\infty}^{z-x}f(x,y)\,\mathrm{d}y\,\mathrm{d}x .$$
Differentiate with respect to $$z$$; the inner upper limit contributes $$f(x,z-x)$$ by the fundamental theorem of calculus, so $$f_Z(z) = \int f(x,z-x)\mathrm{d}x$$. The alternative form follows by the substitution $$x = z-y$$. $$\blacksquare$$
::end

::ex{level="2" title="Example 3.4.2 (Sum of two uniforms: the triangular density)"}
Let $$X,Y$$ be independent $$\Unif(0,1)$$. Then
$$
f_Z(z) = \int_0^1 f_X(x)f_Y(z-x)\,\mathrm{d}x,
$$
and the integrand is $$1$$ only when $$0 \le x \le 1$$ and $$0 \le z-x \le 1$$, i.e. when $$\max(0, z-1) \le x \le \min(1,z)$$. The length of that interval is $$z$$ for $$0\le z\le1$$ and $$2-z$$ for $$1<z\le2$$, so
$$
f_Z(z) = \begin{cases} z, & 0\le z\le1,\\ 2-z, & 1<z\le2,\\ 0 & \text{otherwise.}\end{cases}
$$
This is the triangular density on $$(0,2)$$ with peak $$1$$ at $$z=1$$. Note the maximum of a density can exceed one: here it equals one exactly, but the sum of three uniforms already peaks at $$3/2$$.
::end

::thm{title="Theorem 3.4.3 (Density of a quotient)"}
If $$(X,Y)$$ has joint density $$f$$ and $$\Prob(Y=0)=0$$, then $$W = X/Y$$ has density
$$
f_W(w) = \int_{-\infty}^{\infty}f(wy, y)\,|y|\,\mathrm{d}y .
$$
::end

::proof{title="Proof"}
Transform $$(x,y)\mapsto (w,y)$$ with $$x = wy$$. The Jacobian matrix is $$\begin{pmatrix}y & w\\ 0 & 1\end{pmatrix}$$ with determinant $$y$$, so the joint density of $$(W,Y)$$ is $$f(wy,y)|y|$$, and integrating out $$y$$ gives the marginal. (The absolute value appears because the map reverses orientation when $$y<0$$.) $$\blacksquare$$
::end

::ex{level="3" title="Example 3.4.4 (Ratio of independent exponentials is not exponential)"}
Let $$X,Y$$ be independent $$\Exp(1)$$ and $$W = X/Y$$. Then $$f(wy,y) = e^{-wy}e^{-y}$$ for $$wy>0$$, $$y>0$$, i.e. for $$w>0,y>0$$, and
$$
f_W(w) = \int_0^\infty e^{-y(w+1)}y\,\mathrm{d}y = \frac{1}{(w+1)^{2}},\qquad w>0 .
$$
This is the $$F(2,2)$$ density. The result is heavy-tailed — $$f_W(w)\sim w^{-2}$$ — so $$\E W = \infty$$ even though both $$X$$ and $$Y$$ have finite means. Ratios are far more variable than their components, a fact with practical consequences for any analysis that divides by a noisy quantity.
::end

::thm{title="Theorem 3.4.5 (Maxima and minima of independent variables)"}
For independent $$X_1,\dots,X_n$$ with distribution functions $$F_i$$ and densities $$f_i$$:
$$
F_{\max}(x) = \prod_i F_i(x),\qquad f_{\max}(x) = \sum_i f_i(x)\prod_{j\ne i}F_j(x);
$$
$$
F_{\min}(x) = 1 - \prod_i\big(1-F_i(x)\big),\qquad f_{\min}(x) = \sum_i f_i(x)\prod_{j\ne i}\big(1-F_j(x)\big).
$$
::end

::proof{title="Proof"}
The distribution functions were derived in Theorem 2.7.6. For the maximum's density, differentiate the product: the derivative of $$\prod_i F_i$$ is the sum over $$i$$ of $$f_i$$ times the product of the other factors. For the minimum, differentiate $$1-\prod_i(1-F_i)$$: the derivative of $$-\prod_i(1-F_i)$$ is $$+\sum_i f_i\prod_{j\ne i}(1-F_j)$$. Independence is used only to factorise the probabilities. $$\blacksquare$$
::end

::ex{level="2" title="Example 3.4.6 (Minimum of independent exponentials)"}
Let $$X_1,\dots,X_n$$ be independent with rates $$\lambda_i$$. Then $$\Prob(\min_i X_i > x) = \prod_i e^{-\lambda_i x} = e^{-(\sum_i\lambda_i)x}$$, so the minimum is exponential with rate $$\sum_i \lambda_i$$. The minimum of exponentials is exponential, and its rate is the sum of the rates — the first fact one needs about Poisson processes, where the next event among competing types arrives at the total rate.
::end

::ex{level="2" title="Example 3.4.7 (Product of two variables)"}
If $$(X,Y)$$ has joint density $$f$$, then $$P = XY$$ has density
$$
f_P(p) = \int_{-\infty}^{\infty}f(p/y,\,y)\,\frac{1}{|y|}\,\mathrm{d}y,
$$
obtained by the substitution $$x = p/y$$ with Jacobian $$1/|y|$$. For independent $$\Unif(0,1)$$ variables this gives $$f_P(p) = \int_p^1 \frac{1}{y}\mathrm{d}y = -\ln p$$ on $$(0,1)$$, a density unbounded near zero: products of uniforms cluster near 0, which is why multiplicative processes are dominated by their smallest factors.
::end

::warn{title="Common pitfall"}
When the transformation is not one-to-one, each branch must be counted and the branches added. The sum formula integrates over one variable and therefore automatically handles the two branches of $$\{x+y=z\}$$; the ratio and product formulas do the same. But a transformation such as $$(X,Y)\mapsto (X^{2},Y)$$, or the map $$(X,Y)\mapsto (X+Y, X-Y)$$, requires explicit branch bookkeeping — the next topic does it systematically with Jacobians.
::end

::exercise{title="Exercise 3.4.1" level="1"}
$$X,Y$$ independent $$\Unif(0,1)$$. Find the density of $$Z = X-Y$$.
@@hint
By symmetry it is the triangular density on $$(-1,1)$$.
@@answer
$$f_Z(z) = 1-|z|$$ for $$|z|\le1$$, zero otherwise. (Check: $$\int_{-1}^{1}(1-|z|)\mathrm{d}z = 1$$.)
::end

::exercise{title="Exercise 3.4.2" level="2"}
$$X,Y$$ independent $$\Exp(\lambda)$$. Find the density of $$M = \max(X,Y)$$ and $$\E M$$.
@@hint
$$F_M(x) = (1-e^{-\lambda x})^{2}$$.
@@answer
$$f_M(x) = 2\lambda e^{-\lambda x}(1-e^{-\lambda x}) = 2\lambda e^{-\lambda x} - 2\lambda e^{-2\lambda x}$$, so $$\E M = 2/\lambda - 2/(2\lambda) = 3/(2\lambda)$$. Since $$\E[\min] = 1/(2\lambda)$$ and $$\min+\max = X+Y$$, consistency requires $$\E\min + \E\max = 2/\lambda$$, which holds.
::end

::exercise{title="Exercise 3.4.3" level="3"}
Let $$X\sim\normal(0,1)$$, $$Y\sim\chi^{2}_{\nu}$$ independent. Derive the density of $$T = X/\sqrt{Y/\nu}$$ and verify it matches Definition 2.8.10.
@@hint
Apply the quotient formula with the joint density of $$(X,Y)$$, then recognise a gamma integral.
@@answer
$$f_T(t) = \int_0^\infty \varphi(t\sqrt{y/\nu})f_Y(y)\sqrt{y/\nu}\,\mathrm{d}y$$. Substituting the densities and collecting powers of $$y$$ gives an integrand proportional to $$y^{(\nu+1)/2-1}\exp\big(-\frac{y}{2}(1+t^{2}/\nu)\big)$$, a gamma integral equal to $$\Gamma\big(\frac{\nu+1}{2}\big)\big[\frac{1}{2}(1+t^{2}/\nu)\big]^{-(\nu+1)/2}$$. Multiplying by the constants gives the stated t density. As $$\nu\to\infty$$, $$(1+t^{2}/\nu)^{-\nu/2}\to e^{-t^{2}/2}$$, recovering the normal.
::end

::ref{book="TB3" sec="Ch. 4, §4.3 (Functions of Several Random Variables)"}
::ref{book="TB4" sec="Ch. 2 (Functions of random variables; change of variable)"}
