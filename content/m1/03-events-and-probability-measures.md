---
title: Events and Probability Measures
order: 3
slug: events-and-probability-measures
minutes: 50
kind: Theory
blurb: Events as measurable sets, the axioms in measure form, and how a measure is specified in practice.
objectives: Define a probability measure and verify the axioms in concrete models. || Construct probability measures from a mass function or a density. || Explain the role of the event space and identify measurable sets in standard models. || Use the uniqueness theorem for measures on a generating class.
prereqs: Topic 1.1 (sigma-algebras); Riemann integration for the density examples.
---

# From sets of outcomes to a measure

Topic 1.1 introduced the event space $$\mathcal{F}$$ and stated the axioms. This topic takes them apart: it explains what each axiom does, shows how measures are actually built, and establishes the uniqueness principle that lets us specify a measure on a small class of sets and know it is determined everywhere.

::def{title="Definition 1.3.1 (Probability measure)"}
Let $$(\Omega, \mathcal{F})$$ be a measurable space. A function $$\Prob : \mathcal{F} \to [0,1]$$ is a **probability measure** if

1. $$\Prob(\emptyset) = 0$$ and $$\Prob(\Omega) = 1$$;
2. for any sequence $$A_1, A_2, \dots \in \mathcal{F}$$ of pairwise disjoint events,
$$
\Prob\Big(\bigcup_{n \ge 1} A_n\Big) = \sum_{n \ge 1} \Prob(A_n).
$$

The triple $$(\Omega, \mathcal{F}, \Prob)$$ is a probability space, and the pair $$(\Omega, \mathcal{F}, \Prob)$$ is called a **probability model** for the experiment.
::end

Why these axioms and not others? Axiom 1 fixes the scale: probabilities are fractions of certainty. Axiom 2 is the statement that probability is additive over incompatible alternatives, extended to infinitely many of them. Finite additivity alone would make probability a finitely additive set function, which behaves badly under limits; countable additivity is what makes the limiting operations of Module 4 legitimate.

# Finite additivity and its immediate consequences

Finite additivity is not an extra assumption: it is countable additivity applied to a sequence padded with empty sets.

::prop{title="Proposition 1.3.2 (Finite additivity)"}
If $$A_1, \dots, A_n \in \mathcal{F}$$ are pairwise disjoint then $$\Prob\big(\bigcup_{i=1}^{n} A_i\big) = \sum_{i=1}^{n} \Prob(A_i)$$.
::end

::proof{title="Proof"}
Set $$A_k = \emptyset$$ for $$k > n$$. The sequence $$A_1, A_2, \dots$$ is pairwise disjoint, so countable additivity gives
$$
\Prob\Big(\bigcup_{i=1}^{n} A_i\Big) = \Prob\Big(\bigcup_{i\ge 1} A_i\Big) = \sum_{i \ge 1} \Prob(A_i) = \sum_{i=1}^{n} \Prob(A_i) + \sum_{i > n} \Prob(\emptyset) = \sum_{i=1}^{n}\Prob(A_i). \qquad \blacksquare
$$
::end

Two important special cases follow at once. If $$A \subseteq B$$, then $$B = A \cup (B \setminus A)$$ is a disjoint union, so
$$
\Prob(B) = \Prob(A) + \Prob(B \setminus A) \ge \Prob(A),
$$
which is **monotonicity**. And with $$B = \Omega$$, $$\Prob(A^{c}) = 1 - \Prob(A)$$. Topic 1.5 develops the full list; here the point is that they are all consequences of additivity.

# Specifying a measure: discrete spaces

On a finite or countable space the event space is normally $$2^{\Omega}$$, and a measure is specified by its values on singletons.

::thm{title="Theorem 1.3.3 (Mass functions generate measures)"}
Let $$\Omega$$ be finite or countably infinite and let $$p : \Omega \to [0,1]$$ satisfy $$\sum_{\omega \in \Omega} p(\omega) = 1$$. Then
$$
\Prob(A) = \sum_{\omega \in A} p(\omega), \qquad A \subseteq \Omega,
$$
defines a probability measure on $$2^{\Omega}$$, and every probability measure on $$2^{\Omega}$$ arises this way with $$p(\omega) = \Prob(\{\omega\})$$.
::end

::proof{title="Proof"}
*$$\Prob$$ is a measure.* Clearly $$\Prob(\emptyset) = 0$$ (empty sum) and $$\Prob(\Omega) = 1$$. If $$A_1, A_2, \dots$$ are disjoint with union $$A$$, then because all terms are non-negative the series may be rearranged:
$$
\Prob(A) = \sum_{\omega \in A} p(\omega) = \sum_{n \ge 1} \sum_{\omega \in A_n} p(\omega) = \sum_{n \ge 1} \Prob(A_n),
$$
the middle equality because each $$\omega \in A$$ lies in exactly one $$A_n$$. Non-negativity is what licenses the rearrangement.

*Conversely*, given a measure $$\Prob$$ on $$2^{\Omega}$$, set $$p(\omega) = \Prob(\{\omega\})$$. For any $$A$$, writing $$A$$ as the countable disjoint union of its singletons and applying countable additivity gives $$\Prob(A) = \sum_{\omega \in A} p(\omega)$$. Finally $$\sum_\omega p(\omega) = \Prob(\Omega) = 1$$. $$\blacksquare$$
::end

# Specifying a measure: continuous spaces

On an uncountable space the singletons usually carry no mass, and the measure is specified by a density.

::ex{level="2" title="Example 1.3.4 (A measure from a density)"}
Let $$\Omega = [0,\infty)$$, $$\mathcal{F} = \mathcal{B}([0,\infty))$$, and fix $$\lambda > 0$$. Define
$$
\Prob(A) = \int_A \lambda e^{-\lambda x}\,\mathrm{d}x, \qquad A \in \mathcal{F},
$$
with the integral in the Lebesgue sense (for intervals it coincides with the Riemann integral). Then $$\Prob(\Omega) = \int_0^\infty \lambda e^{-\lambda x}\,\mathrm{d}x = 1$$, non-negativity is clear, and countable additivity follows from the monotone convergence theorem for integrals. This is the exponential distribution with rate $$\lambda$$; it appears in Module 5 as the law of inter-arrival times in a Poisson process.
::end

::ex{level="3" title="Example 1.3.5 (Geometric probability: Buffon's needle, computed)"}
A needle of length $$\ell \le 2r$$ is dropped at random on a floor of parallel lines a distance $$2r$$ apart. Model the drop by the pair $$(\Theta, D)$$ where $$\Theta \in [0,\pi/2)$$ is the angle to the lines and $$D \in [0, r)$$ is the distance from the needle's midpoint to the nearest line, with the uniform measure $$\Prob = \frac{2}{\pi r}\,\mathrm{d}\theta\,\mathrm{d}d$$ on $$\Omega = [0,\pi/2)\times[0,r)$$. The needle crosses a line iff $$D \le \frac{\ell}{2}\sin\Theta$$, so
$$
\Prob(\text{cross}) = \frac{2}{\pi r}\int_0^{\pi/2}\!\!\int_0^{\frac{\ell}{2}\sin\theta} \mathrm{d}d\,\mathrm{d}\theta
= \frac{2}{\pi r}\cdot\frac{\ell}{2}\int_0^{\pi/2}\sin\theta\,\mathrm{d}\theta = \frac{\ell}{\pi r}.
$$
With $$\ell = 2r$$ this is $$2/\pi \approx 0.6366$$, the classical Buffon value. The computation is an example of geometric probability: a probability obtained as a ratio of areas in the sample space.
::end

# Uniqueness: how little you need to specify

In practice one never specifies a measure on every Borel set. The following result, a special case of Dynkin's $$\pi$$–$$\lambda$$ theorem, says that agreement on a class of sets closed under finite intersections forces agreement everywhere.

::thm{title="Theorem 1.3.6 (Uniqueness on a generating $\pi$-system) — supplementary"}
Let $$\mathcal{C} \subseteq \mathcal{F}$$ be closed under finite intersections and satisfy $$\sigma(\mathcal{C}) = \mathcal{F}$$. If two probability measures $$\Prob_1, \Prob_2$$ on $$\mathcal{F}$$ agree on $$\mathcal{C}$$, then they agree on $$\mathcal{F}$$.
::end

::proof{title="Proof sketch"}
Let $$\mathcal{D} = \{A \in \mathcal{F} : \Prob_1(A) = \Prob_2(A)\}$$. One checks that $$\mathcal{D}$$ contains $$\Omega$$, is closed under complementation (subtract from 1), and is closed under countable unions of *disjoint* sets (sum the probabilities). A class with these three properties is a *lambda-system*, or Dynkin system. Dynkin's theorem states that if a lambda-system contains a $$\pi$$-system $$\mathcal{C}$$ then it contains $$\sigma(\mathcal{C})$$. Since $$\mathcal{D} \supseteq \mathcal{C}$$ and $$\sigma(\mathcal{C}) = \mathcal{F}$$, we get $$\mathcal{D} = \mathcal{F}$$. The hard step is Dynkin's theorem itself, proved by showing that the smallest lambda-system containing $$\mathcal{C}$$ is closed under finite intersections and is therefore a sigma-algebra; see Billingsley, *Probability and Measure*, for the complete argument. $$\blacksquare$$
::end

::remark{title="Why this matters"}
Theorem 1.3.6 is the reason a distribution function determines a distribution. Two probability measures on $$\mathbb{R}$$ that agree on all half-lines $$(-\infty, x]$$ agree on the $$\pi$$-system of such half-lines, hence on the Borel sigma-algebra they generate. It is also the reason we may specify a probability measure on a product space by giving its values on rectangles: rectangles form a $$\pi$$-system generating the product sigma-algebra.
::end

::warn{title="Common pitfall"}
Countable additivity is not a formality. On $$\Omega = \mathbb{N}$$ the function assigning $$0$$ to finite sets and $$1$$ to cofinite sets is finitely additive with total mass one, but not countably additive: $$\Prob(\mathbb{N}) = 1$$ while the sum over singletons is $$0$$. Such finitely additive "probabilities" violate continuity from below and support no limit theorems. Kolmogorov's axiom (P3) is what rules them out.
::end

# Summary and key results

::key{title="Key results of this topic"}
- A probability measure is countably additive, normalised, and non-negative on a sigma-algebra.
- Finite additivity, monotonicity and the complement rule are theorems, not axioms.
- On a discrete space a measure is a mass function; on a continuous space it is usually given by a density.
- Agreement on a $$\pi$$-system that generates the sigma-algebra forces agreement of the measures everywhere.
::end

::exercise{title="Exercise 1.3.1" level="1"}
Let $$\Prob(A) = 0.4$$, $$\Prob(B) = 0.5$$ and $$\Prob(A \cap B) = 0.2$$. Find $$\Prob(A \cup B)$$, $$\Prob(A^{c} \cap B^{c})$$ and $$\Prob(A \setminus B)$$.
@@hint
Use inclusion–exclusion, then De Morgan.
@@answer
$$\Prob(A\cup B) = 0.4+0.5-0.2 = 0.7$$. By De Morgan, $$\Prob(A^{c}\cap B^{c}) = 1 - 0.7 = 0.3$$. And $$\Prob(A \setminus B) = \Prob(A) - \Prob(A\cap B) = 0.2$$.
::end

::exercise{title="Exercise 1.3.2" level="2"}
On $$\Omega = \{1,2,3,\dots\}$$ let $$\Prob(\{n\}) = c\,2^{-n}$$. Find $$c$$, then compute $$\Prob(\text{even})$$ and $$\Prob(\{n : n \ge 4\})$$.
@@hint
Geometric series with ratio $$1/2$$.
@@answer
$$\sum_{n\ge1} 2^{-n} = 1$$ so $$c = 1$$. Then $$\Prob(\text{even}) = \sum_{k\ge1} 2^{-2k} = \frac{1/4}{1-1/4} = \frac13$$, and $$\Prob(n \ge 4) = \sum_{n\ge4}2^{-n} = 2^{-3} = 1/8$$.
::end

::exercise{title="Exercise 1.3.3" level="3"}
Show that a probability measure on $$(\mathbb{R}, \mathcal{B}(\mathbb{R}))$$ is determined by its values on the intervals $$(-\infty, x]$$. Deduce that if two random variables have the same distribution function then they have the same distribution.
@@hint
The half-lines are closed under finite intersections, and their generated sigma-algebra is the Borel one; then use Theorem 1.3.6.
@@answer
The class $$\mathcal{C} = \{(-\infty,x] : x \in \mathbb{R}\}$$ is closed under finite intersections since $$(-\infty,x]\cap(-\infty,y] = (-\infty,\min(x,y)]$$. It generates $$\mathcal{B}(\mathbb{R})$$ because $$(a,b] = (-\infty,b]\setminus(-\infty,a]$$ and the half-open intervals generate the Borel sigma-algebra. By Theorem 1.3.6 two measures agreeing on $$\mathcal{C}$$ agree on $$\mathcal{B}(\mathbb{R})$$. Applying this to the measures $$\Prob_X(B) = \Prob(X \in B)$$ and $$\Prob_Y$$: if $$F_X = F_Y$$ then $$\Prob_X((-\infty,x]) = \Prob_Y((-\infty,x])$$ for all $$x$$, so $$\Prob_X = \Prob_Y$$.
::end

::ref{book="TB3" sec="Ch. 1, §1.2 (Probability Axioms)"}
::ref{book="TB4" sec="Ch. 1, Basic Probability (probability as a set function)"}
