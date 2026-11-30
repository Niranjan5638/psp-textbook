---
title: Relationships Among the Modes of Convergence
order: 5
slug: relationships-among-modes
minutes: 50
kind: Theory
blurb: Which convergence implies which, the subsequence theorem, uniform integrability, and the counterexample table.
objectives: Prove the implications that hold among the four modes. || Prove the subsequence criterion for almost sure convergence. || State the uniform integrability condition linking probability and $L^1$ convergence. || Recall the counterexamples showing the remaining implications fail.
prereqs: Topic 4.4; Topic 1.5 (continuity and subadditivity).
---

# The implication diagram

$$
\begin{aligned}
&L^{p}\ (p\ge1) &&\Longrightarrow\quad \text{in probability} &&\Longrightarrow\quad \text{in distribution}\\
&\text{almost surely} &&\Longrightarrow\quad \text{in probability} &&\Longrightarrow\quad \text{in distribution}
\end{aligned}
$$
No other implications hold in general. This topic proves the arrows and documents the gaps.

::thm{title="Theorem 4.5.1 (Almost sure implies in probability)"}
If $$X_n \asto X$$ then $$X_n \pto X$$.
::end

::proof{title="Proof"}
Fix $$\varepsilon>0$$ and let $$A_n = \bigcup_{m\ge n}\{|X_m - X|>\varepsilon\}$$. The events $$A_n$$ decrease and, by Theorem 4.4.10, $$\Prob(A_n)\to0$$. Since $$\{|X_n - X|>\varepsilon\}\subseteq A_n$$, monotonicity gives
$$
\Prob(|X_n-X|>\varepsilon) \le \Prob(A_n) \to 0. \qquad \blacksquare
$$
::end

::thm{title="Theorem 4.5.2 (In probability implies in distribution)"}
If $$X_n \pto X$$ then $$X_n \dto X$$.
::end

::proof{title="Proof"}
Let $$\varepsilon>0$$ and let $$x$$ be a continuity point of $$F_X$$. Then
$$
\{X_n \le x\} \subseteq \{X \le x+\varepsilon\}\cup\{|X_n - X|>\varepsilon\},
$$
so $$F_{X_n}(x) \le F_X(x+\varepsilon) + \Prob(|X_n - X|>\varepsilon)$$. Similarly, from $$\{X \le x - \varepsilon\}\subseteq\{X_n\le x\}\cup\{|X_n-X|>\varepsilon\}$$,
$$
F_X(x-\varepsilon) \le F_{X_n}(x) + \Prob(|X_n-X|>\varepsilon).
$$
Hence $$F_X(x-\varepsilon) - \delta_n \le F_{X_n}(x)\le F_X(x+\varepsilon)+\delta_n$$ with $$\delta_n\to0$$. Letting $$n\to\infty$$ and then $$\varepsilon\downarrow0$$, using continuity of $$F_X$$ at $$x$$, gives $$F_{X_n}(x)\to F_X(x)$$. $$\blacksquare$$
::end

::thm{title="Theorem 4.5.3 ($L^{p}$ implies in probability: Markov)"}
If $$\E|X_n - X|^{p}\to0$$ for $$p>0$$ then $$X_n \pto X$$.
::end

::proof{title="Proof"}
By Markov's inequality applied to $$|X_n-X|^{p}$$,
$$
\Prob(|X_n - X| > \varepsilon) = \Prob\big(|X_n-X|^{p}>\varepsilon^{p}\big) \le \frac{\E|X_n-X|^{p}}{\varepsilon^{p}} \longrightarrow 0. \qquad \blacksquare
$$
::end

::thm{title="Theorem 4.5.4 (Subsequence criterion)"}
$$X_n \pto X$$ if and only if every subsequence $$X_{n_k}$$ contains a further subsequence converging to $$X$$ almost surely.
::end

::proof{title="Proof"}
*Only if.* If $$X_n\pto X$$, choose indices $$n_1<n_2<\cdots$$ with $$\Prob(|X_{n_k}-X|>2^{-k})\le 2^{-k}$$. Then $$\sum_k \Prob(|X_{n_k}-X|>2^{-k})<\infty$$, so by the first Borel–Cantelli lemma (Topic 4.8) only finitely many of these events occur, with probability one; hence $$X_{n_k}\to X$$ a.s.

*If.* Suppose the subsequence property holds but $$\Prob(|X_n-X|>\varepsilon)\not\to0$$. Then there is $$\delta>0$$ and a subsequence with $$\Prob(|X_{n_k}-X|>\varepsilon)\ge\delta$$ for all $$k$$. No further subsequence of that one can converge a.s. (a.s. convergence would force these probabilities to zero by Theorem 4.5.1), contradicting the hypothesis. $$\blacksquare$$
::end

::thm{title="Theorem 4.5.5 (Uniform integrability upgrades in probability to $L^{1}$)"}
Suppose $$X_n\pto X$$, and that $$\{X_n\}$$ is **uniformly integrable**: $$\sup_n\E\big[|X_n|\indicator{|X_n|>M}\big]\to0$$ as $$M\to\infty$$. Then $$\E|X_n - X|\to0$$.
::end

::proof{title="Proof sketch"}
The hypothesis implies $$\sup_n\E|X_n|<\infty$$ and, by Fatou, $$\E|X|<\infty$$. For a truncation at $$M$$,
$$
\E|X_n - X| \le \E\big[|X_n-X|\wedge 2M\big] + \E\big[(|X_n|+|X|)\indicator{|X_n|>M \text{ or } |X|>M}\big].
$$
The first term tends to zero by bounded convergence (bounded continuous function of a sequence converging in probability). The second is controlled by uniform integrability of the $$X_n$$ plus integrability of $$X$$, uniformly in $$n$$, and tends to zero as $$M\to\infty$$. A complete proof is in Durrett, *Probability: Theory and Examples*, §1.6. $$\blacksquare$$
::end

# The counterexamples, tabulated

| Sequence | a.s. | in probability | in $$L^{1}$$ | in distribution | Where |
| --- | --- | --- | --- | --- | --- |
| $$1/n$$ | yes | yes | yes | yes | Example 4.4.5 |
| moving spike indicators | no | yes | yes | yes | Example 4.4.6 |
| $$n\indicator{(0,1/n)}$$ | yes | yes | no | yes | Example 4.4.7 |
| $$-X$$ with $$X$$ normal | no | no | no | yes | Example 4.4.8 |
| $$X_n = n$$ w.p. $$1/n$$, else $$0$$ | no | yes | no | yes (to 0) | Exercise 4.4.2 |
| $$X_n\sim\Unif(0,1/n)$$ | yes | yes | yes | yes | — |
| $$X_n = (-1)^{n}$$ | no | no | no | yes (to Rademacher) | — |

::ex{level="2" title="Example 4.5.6 (A bounded sequence: probability implies $L^{1}$)"}
If $$|X_n|\le M$$ for all $$n$$ and $$X_n \pto X$$, then $$X_n\to X$$ in $$L^{1}$$. Indeed, truncating is unnecessary: $$\E|X_n - X|\le \varepsilon + 2M\Prob(|X_n-X|>\varepsilon)$$, and the second term vanishes. More generally, uniform integrability is exactly the missing hypothesis, and boundedness is its simplest sufficient condition.
::end

::warn{title="Common pitfall"}
"Convergence in distribution to a constant implies convergence in probability to that constant" is true and often used — but it requires the limit to be a **constant**. For a non-degenerate limit it is false, as $$-X \dto X$$ shows. When applying Slutsky's theorem, check which sequence converges to a constant.
::end

::exercise{title="Exercise 4.5.1" level="1"}
Which implications hold between almost sure convergence and $$L^{1}$$ convergence? Give a counterexample for each direction that fails.
@@hint
Use Examples 4.4.7 and a deterministic sequence.
@@answer
Neither implies the other. a.s. $$\not\Rightarrow L^1$$: $$n\indicator{(0,1/n)}$$. $$L^1 \Rightarrow$$ a.s.: take a sequence converging in $$L^1$$ but oscillating, e.g. the moving-spike indicators scaled so that the $$L^1$$ norms vanish but each $$\omega$$ is hit infinitely often (choose interval lengths summing to a finite total yet covering each point infinitely often, which is possible with lengths $$2^{-k}$$ repeated).
::end

::exercise{title="Exercise 4.5.2" level="2"}
Show that if $$X_n \dto c$$ where $$c$$ is a constant then $$X_n \pto c$$.
@@hint
The limit distribution function is a step at $$c$$; use the definition at continuity points $$c\pm\varepsilon$$.
@@answer
$$F_{X_n}(c-\varepsilon)\to0$$ and $$F_{X_n}(c+\varepsilon)\to1$$ since $$c\pm\varepsilon$$ are continuity points of the step function. Hence $$\Prob(|X_n - c|>\varepsilon)\le F_{X_n}(c-\varepsilon) + (1-F_{X_n}(c+\varepsilon))\to0$$.
::end

::exercise{title="Exercise 4.5.3" level="3"}
Prove that $$X_n \asto X$$ implies $$\E[X_n]\to\E[X]$$ only under an additional hypothesis, and identify it.
@@hint
Dominated convergence: need a dominating integrable variable.
@@answer
By the dominated convergence theorem, if $$|X_n|\le Y$$ with $$\E Y<\infty$$ then $$\E X_n\to\E X$$. Without it the conclusion fails: $$n\indicator{(0,1/n)}\asto0$$ but $$\E X_n = 1$$. The sharp general condition is uniform integrability (Theorem 4.5.5), of which domination is a special case.
::end

::ref{book="TB3" sec="Ch. 7, §7.1 (Modes of convergence and their relationships)"}
::ref{book="TB2" sec="Ch. 5, §5.4 (More on convergence almost surely and in probability)"}
