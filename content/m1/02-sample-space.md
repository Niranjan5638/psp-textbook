---
title: Sample Space
order: 2
slug: sample-space
minutes: 40
kind: Theory
blurb: Outcomes, discrete and continuous sample spaces, product spaces and why the choice of $\Omega$ matters.
objectives: Define the sample space of an experiment and justify a chosen description of it. || Distinguish finite, countably infinite and uncountable sample spaces and say which techniques apply to each. || Form product sample spaces for repeated experiments. || Explain why a uniform distribution cannot exist on a countably infinite sample space.
prereqs: Basic set theory; the definition of a probability space from Topic 1.1.
---

# The sample space is a modelling decision

Before any probability can be computed, the experiment must be described. The sample space $$\Omega$$ is the set of all outcomes we are willing to regard as possible. It is not handed to us by nature; it is a modelling choice, and different choices give different (though consistent) mathematics for the same physical situation.

Toss a coin twice. One modeller records the ordered pair, giving $$\Omega = \{HH, HT, TH, TT\}$$ with four outcomes. Another records only the number of heads, giving $$\Omega = \{0,1,2\}$$. Both are legitimate. The first can answer questions about order ("the first toss was a head"), the second cannot. A sample space is adequate exactly when it distinguishes the events you intend to discuss.

::def{title="Definition 1.2.1 (Sample space, outcome, event)"}
The **sample space** $$\Omega$$ of an experiment is the set of all possible outcomes. An element $$\omega \in \Omega$$ is an **outcome** (or sample point). A subset $$A \subseteq \Omega$$ is an **event**, and we say $$A$$ **occurs** if the realised outcome $$\omega$$ lies in $$A$$. $$\Omega$$ itself is the **certain event** and $$\emptyset$$ the **impossible event**.
::end

Two requirements are implicit and worth stating. The outcomes must be *mutually exclusive*: exactly one of them occurs. And they must be *exhaustive*: something in $$\Omega$$ always occurs. A sample space that omits a possible outcome will produce probabilities that do not sum to one; one that allows two outcomes simultaneously is not a sample space but a family of overlapping events.

# Discrete, countable and continuous sample spaces

::def{title="Definition 1.2.2 (Types of sample space)"}
- $$\Omega$$ is **finite** if it has finitely many elements, and **countably infinite** if its elements can be listed as $$\omega_1, \omega_2, \dots$$. Together these are the **discrete** sample spaces.
- $$\Omega$$ is **uncountable** (or **continuous**) if it is neither finite nor countably infinite — for example an interval of the real line.
::end

The distinction is not cosmetic. On a finite sample space every subset is an event, every probability is a finite sum, and counting solves most problems. On a countably infinite space countable additivity is needed and infinite series appear. On an uncountable space neither counting nor summation works; one needs densities or distribution functions, which is the subject of Module 2.

::ex{level="1" title="Example 1.2.3 (Four descriptions of one experiment)"}
A machine produces items until the first defective one appears. Possible descriptions:

1. $$\Omega_1 = \mathbb{N}$$, where $$\omega = n$$ means the first $$n-1$$ items are good and the $$n$$-th is defective. Countably infinite.
2. $$\Omega_2 = \{0,1\}^{\mathbb{N}}$$, the full sequence of good/bad indicators. Uncountably infinite.
3. $$\Omega_3 = [0,\infty)$$, the time at which the defective item is produced. Uncountable.
4. $$\Omega_4 = \{\text{defective before 100 items}, \text{not}\}$$. Finite, and adequate only for one specific question.

Description 1 supports questions about how many items were inspected; description 3 supports questions about time; description 4 supports almost nothing. Choosing $$\Omega_4$$ and then asking for the expected number of inspections is a modelling error, not a mathematical one.
::end

::ex{level="2" title="Example 1.2.4 (Product sample spaces)"}
If an experiment consists of $$n$$ independent repetitions of an experiment with sample space $$\Omega_0$$, the natural sample space is the Cartesian product
$$
\Omega = \Omega_0^{\,n} = \{(\omega_1,\dots,\omega_n) : \omega_i \in \Omega_0\}.
$$
For $$n$$ tosses of a coin, $$\Omega_0 = \{H,T\}$$ and $$|\Omega| = 2^{n}$$. For a continuous reading repeated $$n$$ times, $$\Omega_0 = \mathbb{R}$$ and $$\Omega = \mathbb{R}^{n}$$. The product structure is what allows the independence assumptions of Topic 1.6 to be expressed as a factorisation of the measure on the product.
::end

# There is no uniform distribution on a countable space

A natural first guess is that "equally likely" is always available. It is not.

::thm{title="Theorem 1.2.5 (No uniform probability on a countably infinite space)"}
Let $$\Omega$$ be countably infinite. There is no probability measure $$\Prob$$ on $$2^{\Omega}$$ with $$\Prob(\{\omega\}) = c$$ for all $$\omega \in \Omega$$ and some constant $$c$$.
::end

::proof{title="Proof"}
Suppose such a $$\Prob$$ and $$c$$ exist. Write $$\Omega = \{\omega_1, \omega_2, \dots\}$$. Countable additivity applied to the disjoint union $$\Omega = \bigcup_{n \ge 1} \{\omega_n\}$$ gives
$$
1 = \Prob(\Omega) = \sum_{n \ge 1} \Prob(\{\omega_n\}) = \sum_{n \ge 1} c.
$$
If $$c > 0$$ the series diverges to $$+\infty$$; if $$c = 0$$ the series is $$0$$. Neither equals $$1$$. Hence no such $$c$$ exists. $$\blacksquare$$
::end

The theorem explains why "choose a positive integer at random" is meaningless without further specification, while "choose a point uniformly from $$[0,1]$$" is perfectly well defined: on an uncountable space the mass can be spread continuously, with each point receiving probability zero and intervals receiving their length.

::ex{level="2" title="Example 1.2.6 (A legitimate probability on $\mathbb{N}$)"}
Although no *uniform* law exists on $$\mathbb{N}$$, many non-uniform ones do. For $$\lambda > 0$$ set
$$
\Prob(\{n\}) = e^{-\lambda}\frac{\lambda^{n}}{n!}, \qquad n = 0,1,2,\dots
$$
The masses are non-negative and sum to one because $$\sum_{n\ge 0}\lambda^{n}/n! = e^{\lambda}$$. This is the Poisson distribution, derived in Topic 2.8 as the law of a count of rare events; here it serves as a concrete example of a probability measure on a countably infinite space.
::end

::warn{title="Common pitfall"}
"The outcomes are equally likely, so each has probability $$1/|\Omega|$$" is valid only when $$|\Omega|$$ is finite. For infinite $$\Omega$$ the sentence has no meaning, and for non-uniform experiments even a finite sample space requires weights. Always ask: is the sample space finite, and is the symmetry that justifies equal weights actually present?
::end

# Summary and key results

::key{title="Key results of this topic"}
- $$\Omega$$ is the set of outcomes; events are subsets; the choice of $$\Omega$$ must be exhaustive with mutually exclusive outcomes.
- Discrete sample spaces (finite or countably infinite) allow summation; uncountable ones require densities or distribution functions.
- Repeated experiments are modelled by product spaces $$\Omega_0^{n}$$.
- No probability measure gives every point of a countably infinite space the same positive mass; uniform laws require either a finite space or a continuum.
::end

::exercise{title="Exercise 1.2.1" level="1"}
Describe a sample space for each experiment and say whether it is finite, countably infinite or uncountable: (a) the number of calls arriving at a call centre in one hour; (b) the lifetime of a light bulb; (c) the order in which five runners finish; (d) the number of tosses of a fair coin until the first head.
@@hint
Ask what a single outcome is — a number, a duration, a permutation, a count.
@@answer
(a) $$\Omega = \{0,1,2,\dots\}$$, countably infinite. (b) $$\Omega = [0,\infty)$$, uncountable. (c) $$\Omega = $$ the set of permutations of five runners, finite with $$5! = 120$$ elements. (d) $$\Omega = \{1,2,3,\dots\}$$, countably infinite.
::end

::exercise{title="Exercise 1.2.2" level="2"}
An urn contains 3 red and 2 blue balls. Two are drawn without replacement. Write down a sample space of ordered draws, count its elements, and express the event "both balls are red" as a subset.
@@hint
Ordered draws without replacement: the second draw has one fewer choice.
@@answer
$$\Omega = \{(r_1,r_2) : r_1 \neq r_2,\ r_i \in \{R_1,R_2,R_3,B_1,B_2\}\}$$, so $$|\Omega| = 5 \times 4 = 20$$. The event is the set of ordered pairs of distinct red balls, with $$3 \times 2 = 6$$ elements. Hence $$\Prob = 6/20 = 3/10$$, in agreement with the unordered computation $$\binom{3}{2}/\binom{5}{2} = 3/10$$.
::end

::exercise{title="Exercise 1.2.3" level="3"}
Let $$\Omega = (0,1]$$ with Lebesgue measure. Show that the set of points whose decimal expansion contains no digit 7 has probability zero.
@@hint
Condition on the first $$n$$ digits and let $$n \to \infty$$; the sets decrease.
@@answer
Let $$A_n$$ be the set of points whose first $$n$$ decimal digits avoid 7. Each digit is free among 9 of 10 choices, so $$\Prob(A_n) = (9/10)^{n}$$. The sets decrease to $$A = \bigcap_n A_n$$, and continuity from above (Topic 1.5) gives $$\Prob(A) = \lim_n (9/10)^n = 0$$. The same argument shows any fixed finite pattern is avoided with probability zero, which is the Borel normal-number theorem in miniature.
::end

::ref{book="TB3" sec="Ch. 1, §1.1 (Sample Space)"}
::ref{book="TB2" sec="Ch. 1, §1.1 (Sample space) and §1.2 (Events)"}
