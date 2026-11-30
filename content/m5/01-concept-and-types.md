---
title: Concept, Definition and Types of Stochastic Processes
order: 1
slug: concept-and-types
minutes: 50
kind: Theory
blurb: Processes as indexed families of random variables, finite-dimensional distributions, sample paths and the standard taxonomy.
objectives: Define a stochastic process and its index set and state space. || Use finite-dimensional distributions to specify a process and apply Kolmogorov's consistency theorem. || Classify processes by index set, state space and dependence structure. || Distinguish sample paths from the ensemble.
prereqs: Modules 1–4.
---

# From one variable to a family

A stochastic process is a family of random variables indexed by time. The index set may be discrete ($$\mathbb{N}$$, $$\mathbb{Z}$$) or continuous ($$[0,\infty)$$, $$\mathbb{R}$$), and the state space may be finite, countable or a continuum. Almost every model in applied probability — queues, epidemics, prices, signals, weather — is a stochastic process.

::def{title="Definition 5.1.1 (Stochastic process)"}
Let $$T$$ be an index set and $$(S,\mathcal{S})$$ a measurable space. A **stochastic process** with index set $$T$$ and state space $$S$$ is a family $$\{X_t : t\in T\}$$ of random variables on a common probability space $$(\Omega,\mathcal{F},\Prob)$$, each taking values in $$S$$. For fixed $$\omega$$, the function $$t\mapsto X_t(\omega)$$ is the **sample path** (or trajectory, or realisation) of the process.
::end

Three objects must be distinguished, and confusing them is the commonest source of error:

- the **process** $$\{X_t\}$$, a family of random variables;
- the **sample path** for a fixed $$\omega$$, a deterministic function of time;
- the **finite-dimensional distributions**, the joint laws of $$(X_{t_1},\dots,X_{t_n})$$ for all finite collections of times.

::def{title="Definition 5.1.2 (Finite-dimensional distributions)"}
For $$t_1<\cdots<t_n$$ in $$T$$, the law of the vector $$(X_{t_1},\dots,X_{t_n})$$ is a **finite-dimensional distribution** (f.d.d.) of the process. The collection of all such laws, over all $$n$$ and all choices of times, determines the process up to equality in law.
::end

::thm{title="Theorem 5.1.3 (Kolmogorov consistency) — supplementary"}
A family of finite-dimensional distributions specifies a stochastic process if and only if it is **consistent**: for any permutation $$\pi$$ and any $$t_1,\dots,t_n$$,
$$
\mu_{t_{\pi(1)},\dots,t_{\pi(n)}}(B_1\times\cdots\times B_n) = \mu_{t_1,\dots,t_n}(B_{\pi^{-1}(1)}\times\cdots\times B_{\pi^{-1}(n)}),
$$
and for any $$m<n$$, $$\mu_{t_1,\dots,t_m}(B_1\times\cdots\times B_m) = \mu_{t_1,\dots,t_{n}}\big(B_1\times\cdots\times B_m\times S^{n-m}\big)$$.
::end

::proof{title="Proof sketch"}
Necessity is immediate from the definition. Sufficiency is Kolmogorov's extension theorem: consistency allows the construction of a single probability measure on the product space $$S^{T}$$ whose marginals are the given f.d.d.s, by the Carathéodory extension theorem applied to the algebra of cylinder sets. $$\blacksquare$$
::end

::ex{level="2" title="Example 5.1.4 (A process specified by its f.d.d.s)"}
Let $$X_t = \mu t + \sigma W_t$$ where $$W$$ is standard Brownian motion. Then for $$t_1<\cdots<t_n$$ the vector $$(X_{t_1},\dots,X_{t_n})$$ is multivariate normal with means $$\mu t_i$$ and covariances $$\sigma^{2}\min(t_i,t_j)$$. Specifying these laws for all finite collections specifies the process — this is how Brownian motion is defined without ever writing down the sample space.
::end

# The taxonomy

Processes are classified along four axes.

**By index set.** *Discrete-time* processes have $$T = \{0,1,2,\dots\}$$ or $$\mathbb{Z}$$; the notation is $$X_n$$. *Continuous-time* processes have $$T = [0,\infty)$$ or $$\mathbb{R}$$; the notation is $$X_t$$.

**By state space.** *Discrete-state* (finite or countable $$S$$): counts, states of a machine, alleles. *Continuous-state* ($$S\subseteq\mathbb{R}^{d}$$): temperatures, prices, positions.

**By dependence structure.** *Independent increments*: for $$t_1<\cdots<t_n$$, the increments $$X_{t_2}-X_{t_1},\dots$$ are independent — the Poisson process and Brownian motion are the canonical examples. *Markov*: the future depends on the past only through the present (Topic 5.4). *Martingale*: the conditional expectation of the next value equals the current value. *Stationary*: the law is invariant under time shifts (Topic 5.2).

**By path regularity.** Paths may be continuous, right-continuous with jumps, monotone, or wilder. Regularity matters because it determines which events are measurable and which integrals exist.

::ex{level="1" title="Example 5.1.5 (Four processes, classified)"}
- Tosses of a fair coin: discrete time, state space $$\{0,1\}$$, independent, stationary.
- The number of arrivals by time $$t$$ in a queue: continuous time, state space $$\mathbb{N}$$, independent increments, non-decreasing paths.
- Daily temperature: discrete time, continuous state, dependent, possibly stationary.
- The price of a stock: continuous time, continuous state, dependent, typically not stationary (a martingale model is common).

The same mathematics — Markov chains, say — can serve several of these; the classification tells you which tools apply.
::end

::ex{level="3" title="Example 5.1.6 (Two processes with the same f.d.d.s but different paths)"}
Let $$W_t$$ be standard Brownian motion and define $$\tilde W_t = W_t$$ for all $$t$$ except on a null set where it is modified. Then $$\tilde W$$ has the same finite-dimensional distributions as $$W$$ but different sample paths. Equality in law is weaker than pathwise equality, and this is why statements about path properties (continuity, differentiability) need a convention: Brownian motion is always taken to have continuous paths, which is possible by Kolmogorov's continuity theorem.
::end

::remark{title="Why sample paths matter"}
The f.d.d.s determine all probabilities of events that depend on finitely many times, but path properties such as continuity or the maximum over an interval are not of that form. One therefore chooses a *version* of the process with good paths — continuous for Brownian motion, right-continuous with left limits (càdlàg) for jump processes — and works with that version. The laboratory figures in this textbook plot sample paths, which is exactly the object this remark is about.
::end

::warn{title="Common pitfall"}
"Stationary" is used for two different things: a stationary *process* (the law is time-invariant) and a stationary *distribution* of a Markov chain (a fixed point of the transition operator). They are related but not the same; Topic 5.7 makes the distinction precise. Similarly, "independent increments" is a property of the increments, not of the values.
::end

::exercise{title="Exercise 5.1.1" level="1"}
Classify: (a) the daily closing price of a stock; (b) the number of customers in a queue sampled every minute; (c) the sequence of states visited by a random walk on $$\mathbb{Z}$$.
@@hint
Index set, state space, dependence.
@@answer
(a) discrete time, continuous state, dependent, not stationary. (b) discrete time (sampled), countable state space, dependent, possibly stationary. (c) discrete time, countable state, Markov dependence.
::end

::exercise{title="Exercise 5.1.2" level="2"}
Let $$X_n$$ be i.i.d. with distribution $$F$$. Write down the f.d.d.s and show the process is stationary.
@@hint
The joint law of $$(X_{n_1},\dots,X_{n_k})$$ is a product.
@@answer
$$\mu_{n_1,\dots,n_k} = F^{\otimes k}$$ for any distinct indices; the law does not depend on the indices, so it is invariant under shifts, hence stationary. Independence also makes it ergodic (Topic 5.2).
::end

::exercise{title="Exercise 5.1.3" level="3"}
Show that if a process has independent stationary increments and $$X_0 = 0$$, then $$\E[X_t] = ct$$ for some constant $$c$$ and $$\Var(X_t) = \sigma^{2}t$$ for some $$\sigma^{2}\ge0$$, provided the moments exist.
@@hint
Use the additive Cauchy equation for the mean and the additivity of variance for independent increments.
@@answer
Let $$m(t) = \E X_t$$. Then $$m(s+t) = \E X_{s+t} = \E[X_s] + \E[X_{s+t}-X_s] = m(s)+m(t)$$ by stationarity of increments. The only measurable solutions of Cauchy's equation on $$[0,\infty)$$ are linear, so $$m(t) = ct$$. Similarly $$v(t) = \Var X_t$$ satisfies $$v(s+t) = v(s)+v(t)$$ because the increments are independent, so $$v(t) = \sigma^{2}t$$. Both the Poisson process and Brownian motion satisfy these relations, with $$\sigma^{2} = \lambda$$ and $$\sigma^{2} = 1$$ respectively.
::end

::ref{book="TB2" sec="Ch. 12 (Stochastic processes in a general setup)"}
::ref{book="TB1" sec="Ch. 1, §1.1 (Introduction: definitions and examples)"}
