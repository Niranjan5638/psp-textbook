---
title: Distribution Functions
order: 5
slug: distribution-functions
minutes: 45
kind: Theory
blurb: The cumulative distribution function as the universal description of a random variable.
objectives: Compute the distribution function from a pmf or a density and conversely. || Use $F$ to compute interval probabilities, including at atoms. || Handle mixed distributions and step functions. || Read probabilities off a graph of $F$.
prereqs: Topics 2.2–2.3.
---

# One function that describes everything

A pmf works only for discrete variables, a density only for continuous ones. The distribution function works for every random variable, and it is defined the same way in all cases:
$$
F_X(x) = \Prob(X \le x), \qquad x \in \mathbb{R}.
$$
This is why serious treatments take $$F$$ as the primary object and the pmf or density as derivative descriptions of it.

::def{title="Definition 2.5.1 (Cumulative distribution function)"}
The **cumulative distribution function** (cdf, or distribution function) of a random variable $$X$$ is the function $$F_X : \mathbb{R}\to[0,1]$$ given by $$F_X(x) = \Prob(X \le x)$$. When the variable is clear from context one writes $$F$$.
::end

::prop{title="Proposition 2.5.2 (From pmf or density to $F$)"}
If $$X$$ is discrete with pmf $$p_X$$ then $$F_X(x) = \sum_{y \le x}p_X(y)$$, a step function that jumps by $$p_X(x)$$ at each atom. If $$X$$ has density $$f$$ then $$F_X(x) = \int_{-\infty}^{x}f(t)\,\mathrm{d}t$$, a continuous function.
::end

::proof{title="Proof"}
For the discrete case, $$\{X \le x\} = \bigcup_{y\le x, y \in S}\{X = y\}$$ is a countable disjoint union, so additivity gives the sum. For the continuous case the definition of the density applied to the Borel set $$(-\infty,x]$$ gives the integral. $$\blacksquare$$
::end

::ex{level="1" title="Example 2.5.3 (A step function)"}
Let $$X$$ take values $$0,1,2$$ with probabilities $$0.2, 0.5, 0.3$$. Then
$$
F(x) = \begin{cases} 0, & x < 0,\\ 0.2, & 0 \le x < 1,\\ 0.7, & 1 \le x < 2,\\ 1, & x \ge 2. \end{cases}
$$
The jumps occur at the atoms and have sizes equal to the masses. Reading probabilities: $$\Prob(X=1) = F(1) - F(1^{-}) = 0.7-0.2 = 0.5$$.
::end

::ex{level="2" title="Example 2.5.4 (From density to $F$ and back)"}
Let $$f(x) = 3x^{2}$$ on $$(0,1)$$, zero elsewhere. Then
$$
F(x) = \begin{cases}0, & x \le 0,\\ x^{3}, & 0 < x \le 1,\\ 1, & x > 1.\end{cases}
$$
Conversely, differentiating $$F$$ recovers $$f$$ on $$(0,1)$$. Interval probabilities: $$\Prob(0.5 < X \le 0.8) = F(0.8)-F(0.5) = 0.512 - 0.125 = 0.387$$.
::end

::ex{level="2" title="Example 2.5.5 (A mixed distribution function)"}
The mixed variable of Example 2.1.9 has
$$
F(x) = \begin{cases} 0, & x<0,\\ p + (1-p)(1-e^{-\lambda x}), & x \ge 0.\end{cases}
$$
At $$x=0$$ the value is $$p$$, but the left limit is $$0$$: the function jumps by $$p$$, so $$\Prob(X = 0) = p$$. For $$x>0$$ it is continuous and strictly increasing, with derivative $$(1-p)\lambda e^{-\lambda x}$$. A single function encodes both an atom and a density.
::end

::thm{title="Theorem 2.5.6 (Interval probabilities from $F$)"}
For any random variable and any $$a<b$$:
$$
\Prob(a < X \le b) = F(b) - F(a), \qquad
\Prob(X > a) = 1 - F(a),
$$
$$
\Prob(a \le X \le b) = F(b) - F(a^{-}), \qquad
\Prob(X = a) = F(a) - F(a^{-}),
$$
where $$F(a^{-}) = \lim_{x \uparrow a}F(x)$$.
::end

::proof{title="Proof"}
$$\{X \le b\} = \{X \le a\} \cup \{a < X \le b\}$$ is a disjoint union, so $$F(b) = F(a) + \Prob(a<X\le b)$$. For the second, $$\{X \le b\} = \{X \le a^{-}\}\cup\{a \le X \le b\}$$ where $$\{X\le a^{-}\} = \bigcup_n \{X \le a - 1/n\}$$ increases to it; continuity from below gives its probability as $$F(a^{-})$$. The atom formula is the difference of the two. $$\blacksquare$$
::end

The distinction between $$F(a)$$ and $$F(a^{-})$$ is exactly the distinction between "$$\le a$$" and "$$<a$$". For a continuous variable they coincide; for a discrete variable they differ by the mass at $$a$$, and getting the inequality right is where marks are lost.

::remark{title="Why the cdf is the primitive notion"}
Three reasons. It exists for every random variable, including mixed and singular ones. It determines the distribution uniquely (Theorem 2.6.5). And it is what a computer can estimate from data: the empirical distribution function is a step function converging to $$F$$, which is the basis of the Glivenko–Cantelli theorem and of every nonparametric method.
::end

# Summary and key results

::key{title="Key results of this topic"}
- $$F(x) = \Prob(X\le x)$$ describes every type of random variable.
- Discrete: $$F$$ is a step function with jumps equal to the masses; continuous: $$F$$ is the integral of the density.
- $$\Prob(a<X\le b) = F(b)-F(a)$$, $$\Prob(X=a) = F(a)-F(a^{-})$$.
- A jump in $$F$$ is an atom; a continuous $$F$$ means no atoms.
::end

::exercise{title="Exercise 2.5.1" level="1"}
$$F(x) = 1 - e^{-2x}$$ for $$x\ge0$$, $$0$$ otherwise. Find the density and $$\Prob(1 < X \le 3)$$.
@@hint
Differentiate; use $$F(3)-F(1)$$.
@@answer
$$f(x) = 2e^{-2x}$$ for $$x\ge0$$, i.e. $$\Exp(2)$$. $$\Prob(1<X\le3) = (1-e^{-6})-(1-e^{-2}) = e^{-2}-e^{-6} \approx 0.1329$$.
::end

::exercise{title="Exercise 2.5.2" level="2"}
$$X$$ has $$F(x) = 0$$ for $$x<1$$, $$F(x) = (x-1)/2$$ for $$1\le x<3$$, $$F(x)=1$$ for $$x\ge3$$. Find $$\Prob(X = 1)$$, $$\Prob(X=3)$$ and the density on $$(1,3)$$.
@@hint
Compare the value with the left limit at each point.
@@answer
$$F(1)=0$$ and $$F(1^-)=0$$, so $$\Prob(X=1)=0$$. $$F(3)=1$$, $$F(3^-)=1$$, so $$\Prob(X=3)=0$$. The distribution is continuous (uniform on $$[1,3]$$) with density $$1/2$$ on $$(1,3)$$.
::end

::ref{book="TB3" sec="Ch. 2, §2.2 (Probability distribution of a random variable)"}
::ref{book="TB2" sec="Ch. 6, §1 (Distribution functions)"}
