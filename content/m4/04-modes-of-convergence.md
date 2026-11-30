---
title: Modes of Convergence
order: 4
slug: modes-of-convergence
minutes: 60
kind: Theory
blurb: Almost sure, in probability, in distribution and in $L^p$ convergence, with the counterexamples that separate them.
objectives: State the four definitions precisely. || Prove that each holds or fails in concrete sequences. || Explain why convergence in distribution is weaker than the others. || Recognise the standard counterexamples separating the modes.
prereqs: Modules 1–3; the Borel–Cantelli heuristics of Topic 1.5.
---

# Four different statements

"$$X_n \to X$$" is ambiguous. Four definitions are in use, and they are genuinely different: a sequence can satisfy one and fail another. Every limit theorem in this module names the mode it uses, and the hypotheses are chosen to deliver exactly that mode.

Throughout, $$X, X_1, X_2, \dots$$ are random variables on a common probability space unless stated otherwise.

::def{title="Definition 4.4.1 (Convergence in probability)"}
$$X_n \to X$$ **in probability**, written $$X_n \pto X$$, if for every $$\varepsilon>0$$,
$$
\Prob\big(|X_n - X| > \varepsilon\big) \longrightarrow 0 \quad (n\to\infty).
$$
::end

::def{title="Definition 4.4.2 (Almost sure convergence)"}
$$X_n \to X$$ **almost surely**, written $$X_n \asto X$$, if
$$
\Prob\Big(\lim_{n\to\infty}X_n = X\Big) = 1,
$$
i.e. the set of $$\omega$$ for which the numerical sequence $$X_n(\omega)$$ converges to $$X(\omega)$$ has probability one.
::end

::def{title="Definition 4.4.3 (Convergence in distribution)"}
$$X_n \to X$$ **in distribution** (or in law), written $$X_n \dto X$$, if
$$
F_{X_n}(x) \longrightarrow F_X(x)
$$
at every point $$x$$ at which $$F_X$$ is continuous. Equivalently, $$\E[g(X_n)]\to\E[g(X)]$$ for every bounded continuous $$g$$.
::end

::def{title="Definition 4.4.4 (Convergence in $L^p$)"}
For $$p>0$$, $$X_n \to X$$ **in $$L^{p}$$** if $$\E|X_n|^{p}<\infty$$, $$\E|X|^{p}<\infty$$ and
$$
\E\big[|X_n - X|^{p}\big] \longrightarrow 0 .
$$
For $$p=1$$ this is convergence in mean; for $$p=2$$, convergence in mean square.
::end

The three probabilistic modes concern the *joint* behaviour of $$X_n$$ and $$X$$: they compare the two variables on the same outcome. Convergence in distribution compares only the laws, and says nothing about how $$X_n$$ and $$X$$ are coupled — indeed $$X_n$$ and $$X$$ need not live on the same probability space.

::ex{level="2" title="Example 4.4.5 (All four modes hold)"}
Let $$X_n = X + Y_n$$ where $$Y_n = 1/n$$ with probability one. Then $$|X_n - X| = 1/n$$, so
$$\Prob(|X_n - X|>\varepsilon) = 0$$ for large $$n$$, giving convergence in probability and almost surely; $$\E|X_n-X|^p = n^{-p}\to0$$ gives $$L^{p}$$ convergence; and the distribution functions converge since the laws are shifts by a vanishing amount. Degenerate sequences are the easy case.
::end

::ex{level="3" title="Example 4.4.6 (In probability but not almost surely: the moving spike)"}
Let $$\Omega = [0,1]$$ with Lebesgue measure. Enumerate the intervals
$$
[0,\tfrac12],\ [\tfrac12,1],\ [0,\tfrac13],\ [\tfrac13,\tfrac23],\ [\tfrac23,1],\ [0,\tfrac14],\dots
$$
and let $$X_n$$ be the indicator of the $$n$$-th interval. Then $$\Prob(X_n = 1) = $$ the length of that interval, which tends to $$0$$, so $$X_n \pto 0$$. But for every $$\omega$$, infinitely many intervals contain $$\omega$$ (because intervals of length $$1/k$$ cover the line again and again), so $$X_n(\omega) = 1$$ infinitely often and $$X_n(\omega)$$ does not converge. Hence $$X_n \not\asto 0$$.
::end

::ex{level="3" title="Example 4.4.7 (Almost surely but not in $L^1$)"}
Let $$X_n = n\indicator{(0,1/n)}$$ on $$\Omega = (0,1)$$ with Lebesgue measure. For every $$\omega>0$$, once $$n > 1/\omega$$ we have $$\omega \notin (0,1/n)$$, so $$X_n(\omega) = 0$$ for all large $$n$$: $$X_n \asto 0$$. But
$$
\E|X_n - 0| = n\cdot\frac1n = 1 \not\to 0,
$$
so there is no $$L^{1}$$ convergence. Almost sure convergence controls the *eventual* size of the sequence but not its spikes, and the expectation is sensitive to spikes.
::end

::ex{level="2" title="Example 4.4.8 (In distribution but not in probability)"}
Let $$X\sim\normal(0,1)$$ and $$X_n = -X$$. Then $$X_n \dto X$$ because $$-X$$ has the same normal law; but $$|X_n - X| = 2|X|$$, which is not small, so $$X_n \not\pto X$$. Convergence in distribution does not compare the variables pointwise at all.
::end

::ex{level="2" title="Example 4.4.9 (Convergence of laws with no convergence of variables)"}
Let $$X_n = 1/n$$ with probability one, so $$X_n \asto 0$$ and hence $$X_n\dto 0$$. Now let $$Y_n = n$$ with probability one. Then $$X_n \dto 0$$ and $$Y_n$$ diverges, yet $$X_n + Y_n = n+1/n\to\infty$$. Slutsky-type manipulations require one of the sequences to converge to a constant in probability, not merely in distribution.
::end

::warn{title="Common pitfall"}
For discrete distributions, convergence in distribution does **not** require the pmfs to converge. Let $$X_n$$ be uniform on $$\{1,\dots,n\}$$ scaled by $$1/n$$; the laws converge to a continuous uniform law while every pmf is zero at any fixed non-lattice point. Convergence of distribution functions is the right criterion, and it only holds at continuity points of the limit — at a jump, the limit may differ.
::end

::thm{title="Theorem 4.4.10 (Equivalent forms of almost sure convergence)"}
$$X_n \asto X$$ if and only if for every $$\varepsilon>0$$,
$$
\Prob\big(|X_m - X| > \varepsilon \text{ for some } m \ge n\big) \longrightarrow 0 \quad (n\to\infty).
$$
::end

::proof{title="Proof"}
$$\{X_n \not\to X\} = \bigcup_{\varepsilon>0}\bigcap_{n}\bigcup_{m\ge n}\{|X_m - X|>\varepsilon\} = \bigcup_{k\ge1}\limsup_m\{|X_m - X| > 1/k\}.$$
Now $$\Prob(X_n\to X) = 1$$ iff $$\Prob(\limsup_m\{|X_m-X|>1/k\}) = 0$$ for every $$k$$. Since the events $$A_n^{(k)} = \bigcup_{m\ge n}\{|X_m-X|>1/k\}$$ decrease, continuity from above gives $$\Prob(\limsup_m\{\cdots\}) = \lim_n\Prob(A_n^{(k)})$$, which is the stated condition. $$\blacksquare$$
::end

# Summary and key results

::key{title="Key results of this topic"}
- In probability: the probability of a non-negligible deviation vanishes.
- Almost surely: the whole path converges except on a null set.
- In distribution: the distribution functions converge at continuity points of the limit; only the laws are compared.
- In $$L^{p}$$: the expected $$p$$-th power of the error vanishes.
- The moving spike separates in probability from almost surely; $$n\indicator{(0,1/n)}$$ separates almost sure from $$L^{1}$$; $$-X$$ versus $$X$$ separates distribution from probability.
::end

::exercise{title="Exercise 4.4.1" level="1"}
Let $$X_n = 1/n$$ with probability $$1/2$$ and $$0$$ with probability $$1/2$$. Show $$X_n\pto0$$ and $$X_n\asto0$$.
@@hint
$$|X_n| \le 1/n$$ always.
@@answer
Since $$|X_n|\le 1/n\to0$$ for every $$\omega$$, both convergences hold; also $$L^{1}$$ convergence holds with $$\E|X_n| = 1/(2n)$$.
::end

::exercise{title="Exercise 4.4.2" level="2"}
Let $$X_n$$ take the value $$n$$ with probability $$1/n$$ and $$0$$ otherwise. Show $$X_n\pto0$$ but $$X_n\not\asto0$$ and $$\E X_n = 1 \not\to 0$$.
@@hint
Apply the first Borel–Cantelli lemma to the events $$\{X_n = n\}$$.
@@answer
$$\Prob(|X_n|>\varepsilon) = 1/n\to0$$, so $$X_n\pto0$$. But $$\sum_n\Prob(X_n = n) = \sum 1/n = \infty$$ and the events are independent, so by the second Borel–Cantelli lemma $$X_n = n$$ infinitely often with probability one, hence no almost sure convergence. $$\E X_n = n\cdot(1/n) = 1$$, so no $$L^1$$ convergence either.
::end

::exercise{title="Exercise 4.4.3" level="3"}
Show that if $$X_n \asto X$$ then for any continuous function $$g$$, $$g(X_n)\asto g(X)$$, but the same statement with convergence in distribution requires care: give an example where $$X_n\dto X$$ and $$g$$ is continuous yet $$g(X_n)\not\dto g(X)$$ fails... or prove it holds.
@@hint
The continuous mapping theorem says it does hold for convergence in distribution. Prove it via the bounded-continuous-function characterisation.
@@answer
For almost sure convergence, if $$X_n(\omega)\to X(\omega)$$ then continuity of $$g$$ gives $$g(X_n(\omega))\to g(X(\omega))$$ on the same set of probability one. For convergence in distribution, the continuous mapping theorem states $$X_n\dto X\Rightarrow g(X_n)\dto g(X)$$ for continuous $$g$$: for bounded continuous $$h$$, the composition $$h\circ g$$ is bounded continuous, so $$\E[h(g(X_n))] = \E[(h\circ g)(X_n)]\to\E[(h\circ g)(X)]$$ by the portmanteau characterisation. The statement is true; the care needed is that $$g$$ must be continuous everywhere, or the discontinuity set must carry zero probability under the limit law.
::end

::ref{book="TB3" sec="Ch. 7, §7.1 (Modes of Convergence)"}
::ref{book="TB2" sec="Ch. 5, §5.1 (Convergence of random variables) and §5.4 (More on a.s. and in-probability convergence)"}
