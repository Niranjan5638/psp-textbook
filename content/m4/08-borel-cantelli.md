---
title: Borel–Cantelli Lemmas
order: 8
slug: borel-cantelli
minutes: 50
kind: Theory
blurb: When an event happens infinitely often, the two lemmas, independence, and applications to almost sure statements.
objectives: State and prove both Borel–Cantelli lemmas. || Decide whether an event occurs infinitely often from the sum of probabilities. || Use the lemmas to prove almost-sure convergence statements. || Explain why independence is needed in the second lemma.
prereqs: Topic 1.5 (continuity and subadditivity); Topic 4.4.
---

# Infinitely often

The event "$$A_n$$ occurs infinitely often", written $$\limsup_n A_n$$, is the natural language for almost-sure statements: a sequence converges iff, for every $$\varepsilon$$, the event $$\{|X_n - X|>\varepsilon\}$$ occurs only finitely often. The Borel–Cantelli lemmas translate between the probabilities of the $$A_n$$ and the probability of this event.

::def{title="Definition 4.8.1 (Infinitely often)"}
For events $$A_1,A_2,\dots$$,
$$
\{A_n \text{ i.o.}\} = \limsup_{n}A_n = \bigcap_{n\ge1}\bigcup_{m\ge n}A_m,
$$
the set of outcomes belonging to infinitely many of the $$A_n$$.
::end

::thm{title="Theorem 4.8.2 (First Borel–Cantelli lemma)"}
If $$\sum_{n\ge1}\Prob(A_n) < \infty$$ then $$\Prob(A_n \text{ i.o.}) = 0$$.
::end

::proof{title="Proof"}
For every $$n$$, $$\{A_m \text{ i.o.}\}\subseteq \bigcup_{m\ge n}A_m$$, so by subadditivity
$$
\Prob(A_m \text{ i.o.}) \le \Prob\Big(\bigcup_{m\ge n}A_m\Big) \le \sum_{m\ge n}\Prob(A_m) .
$$
The tail of a convergent series tends to zero as $$n\to\infty$$, so the probability is at most zero. $$\blacksquare$$
::end

No independence is assumed in the first lemma, which is why it is so widely applicable.

::thm{title="Theorem 4.8.3 (Second Borel–Cantelli lemma)"}
If the events $$A_1,A_2,\dots$$ are **independent** and $$\sum_{n\ge1}\Prob(A_n) = \infty$$ then $$\Prob(A_n \text{ i.o.}) = 1$$.
::end

::proof{title="Proof"}
It suffices to show that $$\Prob\big(\bigcap_{m\ge n}A_m^{c}\big) = 0$$ for every $$n$$. By independence,
$$
\Prob\Big(\bigcap_{m=n}^{N}A_m^{c}\Big) = \prod_{m=n}^{N}\big(1-\Prob(A_m)\big) \le \prod_{m=n}^{N}\exp\big(-\Prob(A_m)\big) = \exp\Big(-\sum_{m=n}^{N}\Prob(A_m)\Big),
$$
using $$1-x\le e^{-x}$$. As $$N\to\infty$$ the exponent tends to $$-\infty$$ because the series diverges, so the product tends to $$0$$. By continuity from above,
$$
\Prob\Big(\bigcap_{m\ge n}A_m^{c}\Big) = \lim_{N}\Prob\Big(\bigcap_{m=n}^{N}A_m^{c}\Big) = 0 .
$$
Hence the complement of $$\{A_n \text{ i.o.}\}$$ has probability zero. $$\blacksquare$$
::end

::ex{level="2" title="Example 4.8.4 (Divergent probabilities without independence)"}
Independence is essential in the second lemma. Let $$A_n = A$$ for all $$n$$ with $$\Prob(A) = 1/2$$. Then $$\sum_n \Prob(A_n) = \infty$$ but $$\Prob(A_n \text{ i.o.}) = \Prob(A) = 1/2 \ne 1$$. The events are maximally dependent, and the conclusion fails. There are weaker sufficient conditions (pairwise independence with a summability control, or the Kochen–Stone lemma), but some hypothesis is unavoidable.
::end

::ex{level="2" title="Example 4.8.5 (Almost sure convergence via Borel–Cantelli)"}
Let $$X_n$$ be independent with $$\Prob(X_n = 1) = 1/n^{2}$$ and $$0$$ otherwise. Since $$\sum_n n^{-2}<\infty$$, the first lemma gives $$\Prob(X_n = 1 \text{ i.o.}) = 0$$; hence $$X_n = 0$$ for all large $$n$$ almost surely, and $$X_n \asto 0$$. If instead $$\Prob(X_n = 1) = 1/n$$, the sum diverges and independence gives $$\Prob(X_n = 1 \text{ i.o.}) = 1$$, so $$X_n$$ does not converge at all.
::end

::thm{title="Theorem 4.8.6 (A criterion for almost sure convergence)"}
Let $$X_n$$ be random variables. Then $$X_n \asto 0$$ if and only if for every $$\varepsilon>0$$,
$$
\sum_{n\ge1}\Prob\big(|X_n|>\varepsilon\big) < \infty
$$
is *sufficient*; and if the events $$\{|X_n|>\varepsilon\}$$ are independent for each $$\varepsilon$$, it is also necessary.
::end

::proof{title="Proof"}
Sufficiency: the first Borel–Cantelli lemma gives $$\Prob(|X_n|>\varepsilon \text{ i.o.}) = 0$$ for each $$\varepsilon$$; taking a countable intersection over $$\varepsilon = 1/k$$, for almost every $$\omega$$ there is $$N$$ with $$|X_n(\omega)|\le1/k$$ for $$n\ge N$$ and every $$k$$, i.e. $$X_n(\omega)\to0$$. Necessity under independence: if the sum diverged for some $$\varepsilon$$, the second lemma would give $$\Prob(|X_n|>\varepsilon \text{ i.o.}) = 1$$, contradicting convergence. $$\blacksquare$$
::end

::ex{level="3" title="Example 4.8.7 (The three-series theorem, in outline)"}
Kolmogorov's three-series theorem characterises almost sure convergence of $$\sum_n X_n$$ for independent $$X_n$$ by three conditions on the truncated variables $$Y_n = X_n\indicator{|X_n|\le c}$$: convergence of $$\sum\Prob(|X_n|>c)$$, of $$\sum\E Y_n$$ and of $$\sum\Var Y_n$$. The first is a Borel–Cantelli condition, and the other two are the standard convergence criteria for sums of independent centred variables. This is the tool behind the general strong law.
::end

::remark{title="How the two lemmas divide the work"}
The first lemma gives "probability zero" from a convergent sum, with no hypotheses beyond measurability. The second gives "probability one" from a divergent sum, and needs independence. Almost every almost-sure statement in probability is proved by one of the two, and a surprising number of textbook errors come from using the second without checking independence.
::end

::warn{title="Common pitfall"}
"$$\sum \Prob(A_n) = \infty$$ implies $$\Prob(A_n \text{ i.o.}) = 1$$" is false without independence (Example 4.8.4). Also, $$\Prob(A_n)\to0$$ alone implies nothing about infinitely many occurrences: with $$\Prob(A_n) = 1/n$$ and independence, the events occur infinitely often with probability one, even though each is eventually unlikely.
::end

::exercise{title="Exercise 4.8.1" level="1"}
Let $$\Prob(A_n) = 2^{-n}$$. What is $$\Prob(A_n \text{ i.o.})$$?
@@hint
The series converges.
@@answer
Zero, by the first lemma (no independence needed).
::end

::exercise{title="Exercise 4.8.2" level="2"}
Independent events with $$\Prob(A_n) = 1/\sqrt n$$. What is $$\Prob(A_n \text{ i.o.})$$?
@@hint
$$\sum n^{-1/2}$$ diverges.
@@answer
One, by the second lemma.
::end

::exercise{title="Exercise 4.8.3" level="3"}
Use the Borel–Cantelli lemmas to prove that if $$X_n$$ are independent with $$\Prob(X_n = 1) = p_n$$ and $$\Prob(X_n=0) = 1-p_n$$, then $$X_n\asto0$$ iff $$\sum_n p_n<\infty$$.
@@hint
Apply Theorem 4.8.6 with $$\varepsilon = 1/2$$.
@@answer
If $$\sum p_n<\infty$$, the first lemma gives $$X_n = 1$$ finitely often a.s., hence $$X_n\to0$$. If $$\sum p_n = \infty$$, the events $$\{X_n=1\}$$ are independent and the second lemma gives $$X_n = 1$$ infinitely often a.s., so the sequence does not converge. (Note this is the "converse" direction of Theorem 4.8.6 in the Bernoulli case.)
::end

::ref{book="TB3" sec="Ch. 7, §7.1 and §7.3 (Borel–Cantelli and the strong law)"}
::ref{book="TB2" sec="Ch. 5, §5.3–§5.4 (Strong law and almost sure convergence)"}
