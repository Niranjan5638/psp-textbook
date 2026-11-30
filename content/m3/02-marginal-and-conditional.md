---
title: Marginal and Conditional Distributions
order: 2
slug: marginal-and-conditional
minutes: 55
kind: Theory
blurb: Integrating out variables, conditional laws, conditional densities and the multiplication rule for densities.
objectives: Derive marginal distributions from a joint law. || Compute conditional pmfs and conditional densities. || Interpret a conditional density correctly, including the division by the marginal. || Use the multiplication rule to build joint densities from conditional ones.
prereqs: Topic 3.1; Module 1 conditioning.
---

# Marginals: integrating out what you do not need

Given the joint law of $$(X,Y)$$, the law of $$X$$ alone is obtained by summing or integrating over all values of $$Y$$. This operation — the continuous analogue of the law of total probability — is called marginalisation.

::def{title="Definition 3.2.1 (Marginal distributions)"}
If $$(X,Y)$$ is discrete with joint pmf $$p$$, the **marginal pmf** of $$X$$ is
$$
p_X(x) = \sum_{y}p(x,y),
$$
and symmetrically $$p_Y(y) = \sum_x p(x,y)$$. If $$(X,Y)$$ has joint density $$f$$, the **marginal densities** are
$$
f_X(x) = \int_{-\infty}^{\infty}f(x,y)\,\mathrm{d}y,\qquad f_Y(y) = \int_{-\infty}^{\infty}f(x,y)\,\mathrm{d}x .
$$
::end

::proof{title="Why the density formula is correct"}
$$\Prob(X\in A) = \Prob\big((X,Y)\in A\times\mathbb{R}\big) = \int_{A\times\mathbb{R}}f(x,y)\,\mathrm{d}(x,y) = \int_A\Big(\int_{\mathbb{R}}f(x,y)\,\mathrm{d}y\Big)\mathrm{d}x$$ by Fubini's theorem (the integrand is non-negative, so the interchange is always valid). Hence the inner integral is a density for $$X$$. $$\blacksquare$$
::end

::ex{level="1" title="Example 3.2.2 (Marginals from the table)"}
For the table of Example 3.1.3, $$p_X(0) = 0.2+0.1 = 0.3$$, $$p_X(1) = 0.3+0.4 = 0.7$$, and $$p_Y(0) = 0.5$$, $$p_Y(1) = 0.5$$. Marginals are row and column sums.
::end

::ex{level="2" title="Example 3.2.3 (Marginals of a density on a triangle)"}
For $$f(x,y) = 8xy$$ on $$0<x<y<1$$,
$$
f_X(x) = \int_x^1 8xy\,\mathrm{d}y = 4x(1-x^{2}),\quad 0<x<1;
\qquad
f_Y(y) = \int_0^y 8xy\,\mathrm{d}x = 4y^{3},\quad 0<y<1 .
$$
Both integrate to one, as they must. Note the limits: the inner integral runs from $$x$$ to $$1$$ for $$f_X$$ because the triangle requires $$y>x$$, and from $$0$$ to $$y$$ for $$f_Y$$. Getting the limits wrong is the usual error, and the check "does it integrate to one" catches it.
::end

# Conditional distributions

::def{title="Definition 3.2.4 (Conditional pmf and conditional density)"}
If $$(X,Y)$$ is discrete and $$p_Y(y)>0$$, the **conditional pmf of $$X$$ given $$Y=y$$** is
$$
p_{X\mid Y}(x\mid y) = \frac{p(x,y)}{p_Y(y)}.
$$
If $$(X,Y)$$ has joint density $$f$$ and $$f_Y(y)>0$$, the **conditional density of $$X$$ given $$Y=y$$** is
$$
f_{X\mid Y}(x\mid y) = \frac{f(x,y)}{f_Y(y)} .
$$
::end

For each fixed $$y$$ the conditional pmf is a pmf in $$x$$, and the conditional density integrates to one in $$x$$. That is the operational meaning of the definition: conditioning on $$Y=y$$ restricts the joint law to the slice $$Y=y$$ and renormalises.

::remark{title="A caution about conditioning on a density value"}
For a continuous $$Y$$, the event $$\{Y = y\}$$ has probability zero, so $$f_{X\mid Y}(x\mid y)$$ cannot be defined as $$\Prob(X\le x \given Y=y)$$ by the elementary formula. The correct construction takes a limit over a shrinking conditioning event,
$$
f_{X\mid Y}(x\mid y) = \lim_{h\downarrow0}\frac{\Prob(X\le x,\ y<Y\le y+h)}{\Prob(y<Y\le y+h)},
$$
and the result agrees with the ratio of densities. A fully rigorous treatment defines conditional expectation as a Radon–Nikodym derivative (Topic 4.1). The formula above is the correct computational shortcut, not the definition.
::end

::ex{level="2" title="Example 3.2.5 (Conditional density from Example 3.2.3)"}
With $$f(x,y) = 8xy$$ on $$0<x<y<1$$ and $$f_Y(y) = 4y^{3}$$,
$$
f_{X\mid Y}(x\mid y) = \frac{8xy}{4y^{3}} = \frac{2x}{y^{2}},\qquad 0<x<y .
$$
Check: $$\int_0^y 2x/y^{2}\,\mathrm{d}x = 1$$. So given $$Y=y$$, $$X$$ is distributed on $$(0,y)$$ with a density increasing in $$x$$: larger $$X$$ values are relatively more likely, but they cannot exceed $$y$$. Then
$$
\E[X \given Y=y] = \int_0^y x\cdot\frac{2x}{y^{2}}\mathrm{d}x = \frac{2}{y^{2}}\cdot\frac{y^{3}}{3} = \frac{2y}{3}.
$$
The conditional expectation is a function of $$y$$ — and, evaluated at the random $$Y$$, a random variable, the subject of Topic 4.1.
::end

::ex{level="1" title="Example 3.2.6 (Conditional pmf from the table)"}
In Example 3.1.3, $$p_{X\mid Y}(x\mid 1) = p(x,1)/0.5$$, giving $$0.2$$ at $$x=0$$ and $$0.8$$ at $$x=1$$. Compare with the marginal $$p_X = (0.3,0.7)$$: knowing $$Y=1$$ shifts mass towards $$X=1$$, so the variables are dependent.
::end

# The multiplication rule for densities

Rearranging the definition gives
$$
f(x,y) = f_{X\mid Y}(x\mid y)\,f_Y(y) = f_{Y\mid X}(y\mid x)\,f_X(x),
$$
the continuous analogue of $$\Prob(A\cap B) = \Prob(A\given B)\Prob(B)$$. Iterating produces a chain rule for $$n$$ variables, which is how hierarchical models are specified: give the marginal of the first, the conditional of the second given the first, and so on.

::ex{level="3" title="Example 3.2.7 (Building a joint law from conditionals)"}
Let $$\Theta\sim\Unif(0,1)$$ and, given $$\Theta=\theta$$, let $$X\sim\Exp(\theta)$$. Then the joint density on $$(0,1)\times(0,\infty)$$ is
$$
f(\theta,x) = 1\cdot\theta e^{-\theta x},
$$
and the marginal of $$X$$ is
$$
f_X(x) = \int_0^1\theta e^{-\theta x}\,\mathrm{d}\theta = \Big[-\frac{e^{-\theta x}(1+\theta x)}{x^{2}}\Big]_{0}^{1} = \frac{1 - e^{-x}(1+x)}{x^{2}}, \qquad x>0 .
$$
The result is a heavy-tailed mixture: as $$x\to\infty$$, $$f_X(x)\sim x^{-2}$$, so $$\E X = \infty$$ even though every conditional law has a finite mean $$1/\theta$$. Mixing can destroy moments — a point that reappears in Topic 4.1 with the law of total expectation, which requires the conditional mean to be integrable.
::end

::warn{title="Common pitfall"}
Do not confuse $$f_{X\mid Y}(x\mid y)$$ with $$f_{Y\mid X}(y\mid x)$$. They are related by Bayes' theorem for densities,
$$
f_{X\mid Y}(x\mid y) = \frac{f_{Y\mid X}(y\mid x)f_X(x)}{f_Y(y)},
$$
and the two can look completely different. Writing one where the other is meant is the density version of the base-rate fallacy.
::end

# Summary and key results

::key{title="Key results of this topic"}
- Marginals: sum or integrate out the unwanted coordinate, with limits taken from the support.
- Conditional law: divide the joint by the marginal; it is a genuine law in the remaining coordinate.
- Multiplication rule: $$f(x,y) = f_{X\mid Y}(x\mid y)f_Y(y)$$, iterated for chains.
- Conditional densities given a value of a continuous variable are defined by a limiting argument, not by elementary conditioning.
- Mixtures of well-behaved conditionals can have heavy tails and infinite moments.
::end

::exercise{title="Exercise 3.2.1" level="1"}
$$f(x,y) = 2$$ on the triangle $$0<x<y<1$$. Find both marginals.
@@hint
$$f_X(x) = \int_x^1 2\,\mathrm{d}y$$.
@@answer
$$f_X(x) = 2(1-x)$$ on $$(0,1)$$; $$f_Y(y) = 2y$$ on $$(0,1)$$. Both integrate to one.
::end

::exercise{title="Exercise 3.2.2" level="2"}
For the previous exercise, find $$f_{X\mid Y}(x\mid y)$$ and $$\E[X\given Y=y]$$.
@@hint
Divide by $$f_Y(y) = 2y$$.
@@answer
$$f_{X\mid Y}(x\mid y) = 2/(2y) = 1/y$$ on $$(0,y)$$, i.e. uniform on $$(0,y)$$; so $$\E[X\given Y=y] = y/2$$.
::end

::exercise{title="Exercise 3.2.3" level="3"}
Let $$X\sim\Unif(0,1)$$ and given $$X=x$$ let $$Y\sim\Unif(x,1)$$. Find $$f_Y$$, $$\E[Y]$$ and verify the law of total expectation numerically.
@@hint
$$f(x,y) = 1/(1-x)$$ on $$0<x<y<1$$.
@@answer
$$f_Y(y) = \int_0^{y}\frac{1}{1-x}\mathrm{d}x = -\ln(1-y)$$ on $$(0,1)$$. Then $$\E[Y] = \int_0^1 y(-\ln(1-y))\mathrm{d}y = 3/4$$ (integrate by parts). By the law of total expectation, $$\E[Y] = \E[(1+X)/2] = (1+1/2)/2 = 3/4$$, in agreement.
::end

::ref{book="TB3" sec="Ch. 4, §4.1–§4.2 (Multiple and independent random variables)"}
::ref{book="TB4" sec="Ch. 2 (Marginal and conditional distributions)"}
