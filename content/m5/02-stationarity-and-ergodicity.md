---
title: Stationarity and Ergodicity
order: 2
slug: stationarity-and-ergodicity
minutes: 55
kind: Theory
blurb: Strict and wide-sense stationarity, autocovariance, ergodicity and the ergodic theorem.
objectives: Define strict-sense and wide-sense stationarity and distinguish them. || Compute autocovariance functions and use their properties. || Explain ergodicity and the difference between time and ensemble averages. || State the ergodic theorem and its role in estimation.
prereqs: Topics 5.1; Module 3 (moments and covariance).
---

# Two notions of stationarity

A process is stationary if its probabilistic behaviour does not change with time. The strong version says the whole law is shift-invariant; the weak version says only the first two moments are.

::def{title="Definition 5.2.1 (Strict-sense stationarity)"}
$$\{X_t\}$$ is **strictly stationary** if for every $$n$$, every $$t_1<\cdots<t_n$$ and every shift $$h$$,
$$
(X_{t_1},\dots,X_{t_n}) \disteq (X_{t_1+h},\dots,X_{t_n+h}),
$$
i.e. the finite-dimensional distributions are invariant under time shifts.
::end

::def{title="Definition 5.2.2 (Wide-sense stationarity)"}
$$\{X_t\}$$ with $$\E[X_t^{2}]<\infty$$ is **wide-sense stationary** (WSS) if $$\E X_t = \mu$$ is constant in $$t$$ and
$$
\Cov(X_s, X_t) = \gamma(t-s)
$$
depends only on the lag $$t-s$$. The function $$\gamma$$ is the **autocovariance function**, and $$\rho(h) = \gamma(h)/\gamma(0)$$ is the **autocorrelation function**.
::end

Strict stationarity with finite second moments implies wide-sense stationarity, but not conversely: a process can have constant mean and lag-dependent covariance while its higher-dimensional laws change with time. The converse does hold in one important case — Gaussian processes, where the law is determined by the mean and covariance (Example 5.1.4) — and that is why the distinction is often glossed over in signal processing.

::prop{title="Proposition 5.2.3 (Properties of the autocovariance function)"}
For a WSS process with autocovariance $$\gamma$$:

1. $$\gamma(0) = \Var(X_t) \ge 0$$;
2. $$\gamma(h) = \gamma(-h)$$ (symmetry);
3. $$|\gamma(h)| \le \gamma(0)$$ for all $$h$$;
4. $$\gamma$$ is positive semi-definite: for any $$n$$, times $$t_1,\dots,t_n$$ and constants $$a_1,\dots,a_n$$,
$$
\sum_{i,j}a_ia_j\gamma(t_i - t_j) \ge 0 .
$$
::end

::proof{title="Proof"}
(1) is the definition of variance. (2) $$\Cov(X_{t+h},X_t) = \Cov(X_t,X_{t+h})$$. (3) is Cauchy–Schwarz (Theorem 3.7.3) applied to $$X_{t+h}$$ and $$X_t$$. (4) The left side equals $$\Var\big(\sum_i a_iX_{t_i}\big)\ge0$$. $$\blacksquare$$
::end

::ex{level="2" title="Example 5.2.4 (Autocovariance of a moving average)"}
Let $$X_t = \varepsilon_t + \theta\varepsilon_{t-1}$$ where $$\varepsilon_t$$ are i.i.d. with mean 0 and variance $$\sigma^{2}$$. Then
$$
\gamma(0) = \sigma^{2}(1+\theta^{2}),\qquad \gamma(1) = \theta\sigma^{2},\qquad \gamma(h) = 0 \text{ for } |h|\ge2 .
$$
The autocovariance vanishes beyond lag one because $$X_t$$ and $$X_{t+h}$$ then involve disjoint sets of $$\varepsilon$$'s. This is the MA(1) model, and the cut-off in $$\gamma$$ is its signature.
::end

::ex{level="2" title="Example 5.2.5 (Autocovariance of an AR(1))"}
Let $$X_t = \phi X_{t-1} + \varepsilon_t$$ with $$|\phi|<1$$ and $$\varepsilon_t$$ white noise of variance $$\sigma^{2}$$. Iterating, $$X_t = \sum_{j\ge0}\phi^{j}\varepsilon_{t-j}$$, so
$$
\gamma(h) = \frac{\sigma^{2}\phi^{|h|}}{1-\phi^{2}} .
$$
The autocorrelation decays geometrically at rate $$\phi$$, which is why the AR(1) model captures slowly decaying memory. Note $$\gamma(0) = \sigma^{2}/(1-\phi^{2})$$: as $$\phi\to1$$ the variance blows up, the signature of a near-unit-root process.
::end

# Ergodicity

Stationarity says the law does not change with time. Ergodicity says something stronger and more practically important: that a *single* long realisation is representative of the whole ensemble, so that time averages converge to ensemble averages.

::def{title="Definition 5.2.6 (Ergodicity)"}
A stationary process $$\{X_t\}$$ is **ergodic** (for the mean) if
$$
\frac{1}{T}\int_0^{T}X_t\,\mathrm{d}t \ \longrightarrow\ \E[X_0] \quad\text{in probability (or almost surely)},
$$
and similarly for discrete time with $$\frac1n\sum_{i=1}^{n}X_i$$. More generally, ergodicity means that shift-invariant events have probability zero or one.
::end

::thm{title="Theorem 5.2.7 (Birkhoff–Khinchine ergodic theorem) — supplementary"}
Let $$\{X_t\}$$ be strictly stationary with $$\E|X_0|<\infty$$. Then the time average converges almost surely to a limit $$Y$$ which is shift-invariant, and
$$
\lim_{T\to\infty}\frac1T\int_0^{T}X_t\,\mathrm{d}t = \E[X_0 \given \mathcal{I}] \quad \text{a.s.},
$$
where $$\mathcal{I}$$ is the sigma-algebra of shift-invariant events. If the process is ergodic then $$\mathcal{I}$$ is trivial and the limit is $$\E X_0$$.
::end

::proof{title="Proof sketch"}
The theorem is a consequence of the maximal ergodic inequality: for $$X\ge0$$, $$\lambda\Prob(\sup_n \frac1n\sum_{i\le n}X_i>\lambda)\le\E[X_0]$$, which plays the role of the maximal inequality in the strong law. Applying it to the differences between the time average and its conditional expectation gives almost sure convergence; the limit is invariant by construction, and it equals the conditional expectation by the definition of conditional expectation. See Durrett, *Probability: Theory and Examples*, Ch. 6, for the complete proof. $$\blacksquare$$
::end

::ex{level="2" title="Example 5.2.8 (A stationary but not ergodic process)"}
Let $$X_t = Y$$ for all $$t$$, where $$Y$$ is a non-degenerate random variable. The process is strictly stationary (every shift leaves it unchanged) and wide-sense stationary ($$\gamma(h) = \Var Y$$ for all $$h$$). But the time average is
$$
\frac1T\int_0^{T}X_t\,\mathrm{d}t = Y \ne \E Y
$$
unless $$Y$$ is constant. So stationarity does not imply ergodicity. Intuitively, the process has no memory loss: it never explores the ensemble, because each realisation is frozen at its initial draw.
::end

::remark{title="Why ergodicity is the working hypothesis"}
Every practical estimate of a process mean uses a time average over one realisation. Without ergodicity there is no reason for that average to converge to the ensemble mean — Example 5.2.8 shows it converging to a random limit instead. For Markov chains, ergodicity is implied by irreducibility and positive recurrence (Topic 5.7), which is why those conditions appear in every simulation algorithm.
::end

::ex{level="3" title="Example 5.2.9 (Ergodicity of the AR(1))"}
For $$X_t = \phi X_{t-1}+\varepsilon_t$$ with $$|\phi|<1$$ and $$\varepsilon_t$$ i.i.d. mean zero, the process is stationary and ergodic: it is a causal linear process with summable coefficients ($$\sum_j|\phi|^{j}<\infty$$), and such processes are ergodic. Hence
$$
\frac1n\sum_{i=1}^{n}X_i \asto 0 = \E X_0 .
$$
The summability of the coefficients is the key: it guarantees that the dependence decays fast enough for the average to concentrate.
::end

::warn{title="Common pitfall"}
Stationary does not mean "constant in distribution of each $$X_t$$". A white noise sequence is stationary with independent values, while a constant process is stationary with dependent values. The property is about the *joint* law, and in particular about how dependence changes with lag, not about the marginal.
::end

::exercise{title="Exercise 5.2.1" level="1"}
Is a process with $$\E X_t = 2$$ for all $$t$$ and $$\Cov(X_s,X_t) = e^{-|s-t|}$$ wide-sense stationary? Strictly stationary?
@@hint
WSS needs only mean and covariance; strict needs the whole law.
@@answer
WSS: yes, the covariance depends only on $$|s-t|$$. Strict: not necessarily — WSS says nothing about higher-order laws. If the process is Gaussian, then it is strictly stationary, because a Gaussian process is determined by its mean and covariance.
::end

::exercise{title="Exercise 5.2.2" level="2"}
For white noise with variance $$\sigma^{2}$$, find $$\gamma$$ and $$\rho$$. Is it ergodic for the mean?
@@hint
Independent values, zero covariance at nonzero lags.
@@answer
$$\gamma(0) = \sigma^{2}$$, $$\gamma(h) = 0$$ for $$h\ne0$$, so $$\rho(h) = 1$$ at $$h=0$$ and $$0$$ otherwise. It is ergodic: the strong law gives $$\frac1n\sum X_i\asto\E X_0 = 0$$.
::end

::exercise{title="Exercise 5.2.3" level="3"}
Let $$X_t = A\cos(\omega t) + B\sin(\omega t)$$ with $$A,B$$ independent, mean zero, variance $$\sigma^{2}$$. Find $$\gamma(h)$$ and decide whether the process is ergodic.
@@hint
$$\Cov(X_s,X_t) = \sigma^{2}\cos(\omega(t-s))$$; then examine the time average.
@@answer
$$\Cov(X_s,X_t) = \sigma^{2}[\cos\omega s\cos\omega t + \sin\omega s\sin\omega t] = \sigma^{2}\cos(\omega(t-s))$$, so the process is WSS. It is *not* ergodic: the time average of a realisation is
$$\frac1T\int_0^T (A\cos\omega t + B\sin\omega t)\mathrm{d}t \to 0$$,
which does equal the ensemble mean $$0$$ — so it *is* ergodic for the mean, though the sample autocovariance does not converge to $$\gamma$$ (it oscillates). This is the standard example of a process that is ergodic for the mean but not for the covariance: a single frequency is not enough to explore all frequencies.
::end

::ref{book="TB1" sec="Ch. 4, §4 (Second order processes; covariance functions; wide-sense stationarity)"}
::ref{book="TB2" sec="Ch. 12 (Stationarity and ergodicity in the general setup)"}
