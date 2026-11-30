---
title: Stationary and Limiting Distributions
order: 7
slug: stationary-distributions
minutes: 60
kind: Theory
blurb: Stationary distributions, existence and uniqueness, convergence to the limit, and the ergodic theorem for chains.
objectives: Define a stationary distribution and verify it. || Compute stationary distributions for finite chains. || State and use the convergence theorem for aperiodic positive recurrent chains. || Distinguish stationary from limiting distributions and explain periodicity's role.
prereqs: Topics 5.5–5.6.
---

# Equilibrium

A distribution $$\pi$$ is stationary if starting from $$\pi$$, the chain stays distributed as $$\pi$$ forever. It is the equilibrium of the chain, and it is the object that makes long-run averages computable.

::def{title="Definition 5.7.1 (Stationary distribution)"}
A probability vector $$\pi = (\pi_j)_{j\in S}$$ is **stationary** for $$P$$ if
$$
\pi P = \pi, \qquad\text{i.e.}\qquad \pi_j = \sum_{i\in S}\pi_i p_{ij} \text{ for every } j .
$$
::end

The equations have a name of their own — the **balance equations**: the probability flowing into $$j$$ from all states equals the probability flowing out, in equilibrium.

::thm{title="Theorem 5.7.2 (Stationary distributions and invariance)"}
If $$\pi$$ is stationary then $$\pi P^{n} = \pi$$ for every $$n\ge0$$, and if $$X_0\sim\pi$$ then $$X_n\sim\pi$$ for every $$n$$; moreover the process is strictly stationary.
::end

::proof{title="Proof"}
$$\pi P^{n} = (\pi P)P^{n-1} = \pi P^{n-1} = \cdots = \pi$$ by induction. Then $$\Prob(X_n = j) = (\pi P^{n})_j = \pi_j$$. For strict stationarity, the joint law of $$(X_{n_1},\dots,X_{n_k})$$ is determined by $$\pi$$ and the transition probabilities over the gaps, and the gaps are unchanged by a common shift. $$\blacksquare$$
::end

::ex{level="2" title="Example 5.7.3 (Two-state chain, solved)"}
For $$P = \begin{pmatrix}1-a&a\\ b&1-b\end{pmatrix}$$, the equations $$\pi_1(1-a)+\pi_2b = \pi_1$$ and $$\pi_1 a+\pi_2(1-b) = \pi_2$$ reduce to $$\pi_1 a = \pi_2 b$$, giving
$$
\pi = \Big(\frac{b}{a+b},\ \frac{a}{a+b}\Big).
$$
For $$a = 0.2$$, $$b = 0.3$$: $$\pi = (0.6, 0.4)$$. Note this matches the limit of $$p^{(n)}_{11}$$ computed in Example 5.5.4 — the limit of the transition probabilities is the stationary distribution, which is the content of the next theorem.
::end

::ex{level="2" title="Example 5.7.4 (Ehrenfest chain: stationary is binomial)"}
For the Ehrenfest chain with $$N$$ balls, the stationary distribution is
$$
\pi_i = \binom{N}{i}2^{-N},\qquad i = 0,\dots,N .
$$
*Verification.* The balance equation at $$i$$ reads
$$
\pi_i = \pi_{i-1}\frac{N-i+1}{N} + \pi_{i+1}\frac{i+1}{N} .
$$
Substituting the binomial form, the right side becomes $$2^{-N}\big[\binom{N}{i-1}\frac{N-i+1}{N}+\binom{N}{i+1}\frac{i+1}{N}\big]$$, and using $$\binom{N}{i-1}(N-i+1) = i\binom{N}{i}$$ and $$\binom{N}{i+1}(i+1) = (N-i)\binom{N}{i}$$, this equals $$2^{-N}\binom{N}{i}[i + N - i]/N = \pi_i$$. So the binomial distribution is stationary — the equilibrium of the urn model is the same as drawing each ball independently with probability $$1/2$$. $$\blacksquare$$
::end

::thm{title="Theorem 5.7.5 (Existence and uniqueness for finite chains)"}
A finite irreducible chain has a unique stationary distribution, and it satisfies $$\pi_i>0$$ for all $$i$$. More generally, an irreducible chain has a stationary distribution if and only if it is positive recurrent, and then the stationary distribution is unique with
$$
\pi_i = \frac{1}{m_i},
$$
where $$m_i$$ is the mean return time to $$i$$.
::end

::proof{title="Proof sketch"}
Uniqueness in the finite irreducible case follows from Perron–Frobenius: $$P$$ has eigenvalue $$1$$ with multiplicity one and all other eigenvalues of modulus at most one; the left eigenvector for $$1$$ can be chosen positive and normalised to a distribution. For the interpretation, the ergodic theorem for chains (Theorem 5.7.7) gives that the long-run proportion of time spent in $$i$$ is $$1/m_i$$, and this proportion must satisfy the balance equations, so it is the stationary distribution. Existence for positive recurrent chains follows by constructing the limit of the occupation measures. $$\blacksquare$$
::end

::thm{title="Theorem 5.7.6 (Convergence to the stationary distribution)"}
Let the chain be irreducible, aperiodic and positive recurrent with stationary distribution $$\pi$$. Then for every starting state $$i$$,
$$
p_{ij}^{(n)} \longrightarrow \pi_j \quad (n\to\infty) \text{ for every } j,
$$
equivalently $$P^{n}\to \mathbf{1}\pi$$ in every entry. If the chain is periodic with period $$d$$, then $$P^{nd}\to$$ a limit depending on the residue class of the starting state, and $$P^{n}$$ does not converge.
::end

::proof{title="Proof sketch"}
The aperiodic case is proved by a coupling argument: run two copies of the chain from different starting states, and show that they meet with probability one, after which they coincide. The meeting time is finite because irreducibility and aperiodicity make the transition probabilities uniformly positive on a suitable block of steps. Once coupled, the two chains have the same law, so the law of $$X_n$$ forgets the initial state. The limit is stationary because $$\pi P^{n} = \pi$$ for all $$n$$ and the limit of $$P^{n}$$ must satisfy the same identity. For the periodic case, the chain returns to the same residue class after multiples of $$d$$, which produces the $$P^{nd}$$ limit. $$\blacksquare$$
::end

::ex{level="2" title="Example 5.7.7 (Periodicity prevents convergence, not stationarity)"}
For the deterministic cycle $$P = \begin{pmatrix}0&1\\1&0\end{pmatrix}$$, the stationary distribution is $$(1/2,1/2)$$, but $$P^{n}$$ alternates between $$P$$ and the identity. Starting from state 1, the chain is in state 1 at even times and state 2 at odd times: there is no limiting distribution in the sense of convergence of $$p^{(n)}_{ij}$$, although the time-average does converge to $$\pi$$. The distinction between *limiting* and *stationary* distribution is exactly this: a limit may fail to exist, while the stationary distribution always does (for positive recurrent chains).
::end

::thm{title="Theorem 5.7.8 (Ergodic theorem for Markov chains)"}
For an irreducible positive recurrent chain with stationary distribution $$\pi$$, and any function $$f$$ with $$\sum_i\pi_i|f(i)|<\infty$$,
$$
\frac1n\sum_{k=0}^{n-1}f(X_k) \ \asto\ \sum_{i\in S}\pi_i f(i) .
$$
No aperiodicity is needed: time averages converge even when $$P^{n}$$ does not.
::end

::proof{title="Proof sketch"}
Decompose the path into excursions between visits to a fixed state $$i$$. The excursions are i.i.d. by the Markov property, and the proportion of time spent in state $$j$$ during an excursion has mean $$\pi_j$$ by the renewal-reward theorem. Applying the strong law to the i.i.d. excursion rewards gives the result. $$\blacksquare$$
::end

::ex{level="3" title="Example 5.7.9 (Reversible chains and detailed balance)"}
If there is a distribution $$\pi$$ with
$$
\pi_i p_{ij} = \pi_j p_{ji} \quad\text{for all } i,j,
$$
the chain is **reversible** and $$\pi$$ is stationary: summing over $$i$$ gives $$\sum_i \pi_i p_{ij} = \pi_j\sum_i p_{ji} = \pi_j$$. Detailed balance is a *sufficient* condition, much easier to check than the full balance equations, and it is the basis of Markov chain Monte Carlo: the Metropolis–Hastings algorithm constructs a chain whose detailed balance equations hold for a prescribed target $$\pi$$, so that simulating the chain samples from that target.
::end

::warn{title="Common pitfall"}
A stationary distribution need not be a limiting distribution (periodic chains), and a limiting distribution need not be stationary (transient chains can converge to a distribution on an absorbing class that ignores the rest). The correct statements require irreducibility, positive recurrence and aperiodicity, and each hypothesis is there for a reason.
::end

::exercise{title="Exercise 5.7.1" level="1"}
Find the stationary distribution of $$P = \begin{pmatrix}0.7&0.3\\0.4&0.6\end{pmatrix}$$.
@@hint
Solve $$\pi_1(0.3) = \pi_2(0.4)$$ with $$\pi_1+\pi_2 = 1$$.
@@answer
$$0.3\pi_1 = 0.4\pi_2$$ and $$\pi_1+\pi_2 = 1$$ give $$\pi = (4/7, 3/7) \approx (0.5714, 0.4286)$$.
::end

::exercise{title="Exercise 5.7.2" level="2"}
For the chain of Example 5.5.5, verify that $$(0.25,0.5,0.25)$$ is stationary.
@@hint
Multiply the vector by $$P$$.
@@answer
Row 1: $$0.25(0.5)+0.5(0.25) = 0.125+0.125 = 0.25$$. Row 2: $$0.25(0.5)+0.5(0.5)+0.25(0.5) = 0.5$$. Row 3: symmetric to row 1, $$0.25$$. So $$\pi P = \pi$$. The chain is periodic with period 2, so $$P^{n}$$ does not converge, but the stationary distribution is still unique.
::end

::exercise{title="Exercise 5.7.3" level="3"}
Show that if a finite irreducible chain has a self-loop at some state then the stationary distribution is the limiting distribution, and that the convergence is geometrically fast when the second eigenvalue has modulus $$<1$$.
@@hint
A self-loop gives aperiodicity; the rate is governed by the second largest eigenvalue modulus.
@@answer
The self-loop makes the chain aperiodic (Exercise 5.6.3), so Theorem 5.7.6 applies and $$P^{n}\to\mathbf{1}\pi$$. Writing the spectral decomposition $$P = \mathbf{1}\pi + \sum_{k\ge2}\lambda_k v_kw_k^{\top}$$, the deviation $$P^{n}-\mathbf{1}\pi = \sum_{k\ge2}\lambda_k^{n}v_kw_k^{\top}$$ decays like $$|\lambda_2|^{n}$$, where $$\lambda_2$$ is the eigenvalue of second largest modulus. This is the standard bound on the mixing time, and it is why the convergence rate is called geometric.
::end

::ref{book="TB1" sec="Ch. 2 (Stationary distributions of a Markov chain: existence, uniqueness, limiting distributions)"}
::ref{book="TB2" sec="Ch. 5, §5 (Classification of states and ergodicity; stationary distributions)"}
