---
title: Properties of CDF
order: 6
slug: properties-of-cdf
minutes: 45
kind: Theory
blurb: The characterising properties of distribution functions, uniqueness, atoms, quantiles and the decomposition.
objectives: State and prove the three characterising properties of a distribution function. || Show that a distribution function determines the distribution. || Relate discontinuities to atoms and continuity to the absence of atoms. || Define and use the quantile function.
prereqs: Topics 2.5; Module 1 continuity of measures.
---

# Which functions are distribution functions?

Not every non-decreasing function is a cdf. The characterisation is sharp and short: right-continuity, monotonicity, and the correct limits at $$\pm\infty$$.

::thm{title="Theorem 2.6.1 (Characterisation)"}
A function $$F : \mathbb{R}\to[0,1]$$ is the distribution function of some random variable if and only if

1. $$F$$ is non-decreasing;
2. $$F$$ is right-continuous: $$F(x) = F(x^{+}) = \lim_{y\downarrow x}F(y)$$ for every $$x$$;
3. $$\lim_{x\to-\infty}F(x) = 0$$ and $$\lim_{x\to+\infty}F(x) = 1$$.
::end

::proof{title="Proof (necessity)"}
(1) If $$x \le y$$ then $$\{X\le x\}\subseteq\{X \le y\}$$, so $$F(x)\le F(y)$$ by monotonicity of $$\Prob$$.

(2) Let $$x_n \downarrow x$$. Then the events $$\{X \le x_n\}$$ decrease to $$\bigcap_n\{X\le x_n\} = \{X\le x\}$$, so by continuity from above $$\Prob(X\le x_n)\to\Prob(X\le x)$$, i.e. $$F(x^{+}) = F(x)$$.

(3) Let $$x_n \downarrow -\infty$$. The events $$\{X\le x_n\}$$ decrease to $$\bigcap_n\{X\le x_n\} = \emptyset$$, so $$F(x_n)\to0$$. Similarly for $$x_n\uparrow+\infty$$ the events increase to $$\Omega$$, so $$F\to1$$. $$\blacksquare$$
::end

::proof{title="Proof (sufficiency, sketch)"}
Given such an $$F$$, define a set function on intervals by $$\mu((a,b]) = F(b)-F(a)$$ and extend it to the Borel sigma-algebra by the Carathéodory extension theorem; conditions (1)–(3) guarantee $$\mu\ge0$$, additivity on disjoint half-open intervals, and $$\mu(\mathbb{R}) = 1$$. Then take $$\Omega = \mathbb{R}$$, $$\Prob = \mu$$ and $$X$$ the identity map, so that $$F_X(x) = \mu((-\infty,x]) = F(x)$$. The extension theorem is the substantive analytic input; see Billingsley, *Probability and Measure*, §3 for the construction. $$\blacksquare$$
::end

::warn{title="Common pitfall"}
Right-continuity, not left-continuity, is required, and the choice is a convention tied to defining $$F(x) = \Prob(X\le x)$$. If one defined $$F$$ with a strict inequality one would need left-continuity instead. Both conventions exist in the literature; mixing them produces off-by-an-atom errors. This textbook uses $$F(x) = \Prob(X \le x)$$ throughout.
::end

::thm{title="Theorem 2.6.2 (Atoms are the jumps)"}
For every $$x$$, $$\Prob(X = x) = F(x) - F(x^{-})$$. Hence $$F$$ is continuous at $$x$$ if and only if $$x$$ is not an atom, and the set of atoms is at most countable.
::end

::proof{title="Proof"}
The first identity is Theorem 2.5.6. If $$F$$ is continuous at $$x$$ the jump is zero, so $$\Prob(X=x)=0$$. For countability: for each $$n$$ there are at most $$n$$ atoms with mass exceeding $$1/n$$, since the masses sum to one; the atoms are the countable union over $$n$$ of these finite sets. $$\blacksquare$$
::end

::thm{title="Theorem 2.6.3 ($F$ determines the distribution)"}
If $$F_X = F_Y$$ then $$\Prob_X = \Prob_Y$$, i.e. $$\Prob(X\in B) = \Prob(Y\in B)$$ for every Borel $$B$$.
::end

::proof{title="Proof"}
Let $$\mu_1(B) = \Prob(X\in B)$$ and $$\mu_2(B) = \Prob(Y\in B)$$. Both agree on the half-lines $$(-\infty,x]$$ because the distribution functions agree. The half-lines are closed under finite intersection and generate $$\mathcal{B}(\mathbb{R})$$, so by the uniqueness theorem for measures on a $$\pi$$-system (Theorem 1.3.6) the measures agree on all Borel sets. $$\blacksquare$$
::end

::thm{title="Theorem 2.6.4 (Decomposition into discrete and continuous parts)"}
Every distribution function can be written as
$$
F = \alpha F_d + (1-\alpha)F_c,
$$
where $$\alpha = \sum_{x}\big(F(x)-F(x^{-})\big)$$ is the total atom mass, $$F_d$$ is the normalised step part supported on the atoms, and $$F_c$$ is continuous.
::end

::proof{title="Proof sketch"}
Enumerate the atoms $$x_1,x_2,\dots$$ with masses $$p_i$$. Define the step function $$S(x) = \sum_{i: x_i \le x}p_i$$. Then $$F - S$$ is non-decreasing, has no jumps (every jump of $$F$$ has been removed), and tends to $$0$$ at $$-\infty$$ and to $$1-\alpha$$ at $$+\infty$$. If $$\alpha<1$$, dividing by $$1-\alpha$$ gives a continuous distribution function. $$\blacksquare$$
::end

# Quantiles

::def{title="Definition 2.6.5 (Quantile function)"}
For $$u \in (0,1)$$ the **quantile function** of $$F$$ is
$$
Q(u) = F^{-1}(u) = \inf\{x : F(x) \ge u\}.
$$
When $$F$$ is continuous and strictly increasing this is the ordinary inverse.
::end

The infimum is needed because $$F$$ may have flat stretches (no $$x$$ with $$F(x)=u$$) or jumps (many such $$x$$). The definition picks the leftmost admissible point, which makes $$Q$$ left-continuous and guarantees $$F(Q(u)) \ge u$$.

::ex{level="2" title="Example 2.6.6 (Quantiles of the exponential)"}
For $$F(x) = 1-e^{-\lambda x}$$, solve $$1-e^{-\lambda x} = u$$: $$Q(u) = -\ln(1-u)/\lambda$$. The median is $$Q(0.5) = \ln 2/\lambda$$, and the interquartile range is $$Q(0.75)-Q(0.25) = \ln 3/\lambda$$.
::end

::thm{title="Theorem 2.6.7 (Simulation from any distribution) — supplementary"}
If $$U\sim\Unif(0,1)$$ then $$X = Q(U)$$ has distribution function $$F$$.
::end

::proof{title="Proof"}
$$\Prob(X \le x) = \Prob(Q(U)\le x) = \Prob(U \le F(x))$$ because $$Q(u)\le x \iff u \le F(x)$$ (both mean that some $$y\le x$$ has $$F(y)\ge u$$). Since $$U$$ is uniform, $$\Prob(U\le F(x)) = F(x)$$. $$\blacksquare$$
::end

Theorem 2.6.7 is the inverse-transform method used in every simulation, including the laboratory figures in this textbook: generate a uniform, push it through the quantile function, and the result has the required distribution.

# Summary and key results

::key{title="Key results of this topic"}
- $$F$$ is a cdf iff it is non-decreasing, right-continuous, with limits $$0$$ and $$1$$.
- Atoms are exactly the jumps; there are at most countably many.
- $$F$$ determines the distribution uniquely (via the $$\pi$$-system uniqueness theorem).
- Every $$F$$ splits into a discrete and a continuous part.
- $$Q(u) = \inf\{x : F(x)\ge u\}$$, and $$Q(U)$$ has distribution $$F$$.
::end

::exercise{title="Exercise 2.6.1" level="1"}
Is $$F(x) = x^{2}$$ for $$0\le x\le 1$$ (with $$F=0$$ below, $$1$$ above) a distribution function?
@@hint
Check monotonicity, right-continuity and the limits.
@@answer
Yes: it is non-decreasing on $$[0,1]$$, continuous, $$0$$ for $$x<0$$ and $$1$$ for $$x>1$$. Its density is $$2x$$ on $$(0,1)$$.
::end

::exercise{title="Exercise 2.6.2" level="2"}
Let $$F$$ be a cdf with $$F(x) = 1/2$$ for $$x \in [0,1)$$. What does this tell you about the distribution?
@@hint
A flat stretch means no mass there; a jump at 1.
@@answer
There is no probability in $$(0,1)$$ (since $$F$$ does not increase), and $$F$$ jumps by $$1/2$$ at $$x=1$$, so $$\Prob(X=1)=1/2$$. Together with the remaining mass, the distribution has an atom of size $$1/2$$ at 1; the rest lies elsewhere (for instance an atom at 0 of size $$1/2$$ would make $$F(0^-) = 0$$ and $$F(0)=1/2$$ consistent).
::end

::exercise{title="Exercise 2.6.3" level="3"}
Show that the quantile function satisfies $$F(Q(u)) \ge u$$ and that $$Q(F(x)) \le x$$, and explain why equality can fail at a flat stretch of $$F$$.
@@hint
Use the definition of the infimum and the right-continuity of $$F$$.
@@answer
By definition of the infimum, for every $$\varepsilon>0$$ there is $$y \le Q(u)+\varepsilon$$ with $$F(y)\ge u$$; right-continuity then gives $$F(Q(u))\ge u$$. For the second, $$F(x) \ge u$$ means $$x$$ belongs to the set whose infimum is $$Q(u)$$, so $$Q(u)\le x$$; taking $$u = F(x)$$ gives $$Q(F(x))\le x$$. If $$F$$ is flat at level $$u$$ on $$[a,b)$$, then $$Q(u) = a$$ and $$F(Q(u)) = F(a) > u$$, so the first inequality is strict.
::end

::ref{book="TB3" sec="Ch. 2, §2.2 and §2.3 (Distribution functions; discrete and continuous variables)"}
::ref{book="TB4" sec="Ch. 2, Random Variables and Probability Distributions (distribution functions)"}
