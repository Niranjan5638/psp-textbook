---
title: Time Series Analysis
order: 3
slug: time-series
minutes: 50
kind: Techniques
blurb: Autocorrelation, the AR(1) and MA(1) models, stationarity in practice, and the correlogram.
objectives: Compute and interpret autocovariance and autocorrelation functions. || Derive the properties of the AR(1) and MA(1) models. || Explain how a correlogram identifies dependence structure. || Distinguish trend, seasonality and stationarity.
prereqs: Topic 5.2; Module 3 covariance.
---

# What a time series is

A time series is a single realisation of a discrete-time process, observed at equally spaced times: $$x_1,\dots,x_n$$. The analysis has to work from one path, which is why ergodicity (Topic 5.2) is the enabling assumption: it is what allows sample autocovariances to estimate population ones.

::def{title="Definition 5.3.1 (Sample autocovariance and autocorrelation)"}
For observations $$x_1,\dots,x_n$$ with sample mean $$\bar x$$, the **sample autocovariance** at lag $$h$$ is
$$
\hat\gamma(h) = \frac1n\sum_{t=1}^{n-h}(x_{t+h}-\bar x)(x_t - \bar x),\qquad 0\le h<n,
$$
and the **sample autocorrelation** is $$\hat\rho(h) = \hat\gamma(h)/\hat\gamma(0)$$. A plot of $$\hat\rho(h)$$ against $$h$$ is the **correlogram**.
::end

::prop{title="Proposition 5.3.2 (Properties of the sample autocorrelation)"}
$$\hat\rho(0) = 1$$, $$|\hat\rho(h)|\le1$$, and for a white noise series of length $$n$$ the values $$\hat\rho(h)$$ for $$h\ne0$$ are approximately $$\normal(0,1/n)$$, so values outside $$\pm1.96/\sqrt n$$ are evidence of dependence at the 5% level.
::end

::proof{title="Proof sketch"}
The first two properties are immediate. For the third, for independent zero-mean observations, $$\sqrt n\,\hat\rho(h)$$ is asymptotically standard normal by the CLT applied to a sum of products, with the variance computed from the fourth moments; the factor $$1/\sqrt n$$ is the same $$\sqrt n$$ scaling as everywhere else. $$\blacksquare$$
::end

# Two workhorse models

::def{title="Definition 5.3.3 (AR(1) and MA(1))}
With white noise $$\varepsilon_t$$ of mean 0 and variance $$\sigma^{2}$$:

- **AR(1)**: $$X_t = \phi X_{t-1} + \varepsilon_t$$, with $$|\phi|<1$$ for stationarity;
- **MA(1)**: $$X_t = \varepsilon_t + \theta\varepsilon_{t-1}$$.
::end

::thm{title="Theorem 5.3.4 (Properties of the AR(1))"}
For $$|\phi|<1$$ the AR(1) has the stationary solution
$$
X_t = \sum_{j\ge0}\phi^{j}\varepsilon_{t-j},
$$
with $$\E X_t = 0$$, $$\Var X_t = \sigma^{2}/(1-\phi^{2})$$, and $$\gamma(h) = \sigma^{2}\phi^{|h|}/(1-\phi^{2})$$. Hence $$\rho(h) = \phi^{|h|}$$.
::end

::proof{title="Proof"}
Iterating the recursion $$X_t = \phi X_{t-1}+\varepsilon_t$$ gives $$X_t = \phi^{k}X_{t-k} + \sum_{j=0}^{k-1}\phi^{j}\varepsilon_{t-j}$$. For $$|\phi|<1$$ the first term vanishes in mean square as $$k\to\infty$$ (its variance is $$\phi^{2k}\Var X_{t-k}$$, bounded by $$\phi^{2k}\cdot$$ a finite constant when the stationary variance is finite), leaving the infinite sum. The sum converges absolutely in mean square because $$\sum_j\phi^{2j}<\infty$$. Its variance is $$\sigma^{2}\sum_j\phi^{2j} = \sigma^{2}/(1-\phi^{2})$$. For the covariance, using independence of the $$\varepsilon$$'s,
$$
\gamma(h) = \sigma^{2}\sum_{j\ge0}\phi^{j}\phi^{j+h} = \sigma^{2}\phi^{h}/(1-\phi^{2}),\qquad h\ge0,
$$
and symmetry gives the general formula. $$\blacksquare$$
::end

::thm{title="Theorem 5.3.5 (Properties of the MA(1))"}
For the MA(1): $$\E X_t = 0$$, $$\gamma(0) = \sigma^{2}(1+\theta^{2})$$, $$\gamma(1) = \theta\sigma^{2}$$, and $$\gamma(h) = 0$$ for $$|h|\ge2$$. Hence $$\rho(1) = \theta/(1+\theta^{2})$$, whose maximum over $$\theta$$ is $$1/2$$.
::end

::proof{title="Proof"}
Expand the product $$X_{t+h}X_t$$ and use independence of the $$\varepsilon$$'s: only pairs sharing an $$\varepsilon$$ survive. For $$h=0$$ the surviving terms are $$\varepsilon_t^{2}$$ and $$\theta^{2}\varepsilon_{t-1}^{2}$$, giving $$\sigma^{2}(1+\theta^{2})$$; for $$h=1$$ the term $$\theta\varepsilon_t^{2}$$ survives, giving $$\theta\sigma^{2}$$; for $$h\ge2$$ no term survives. The bound on $$\rho(1)$$ follows by maximising $$\theta/(1+\theta^{2})$$, whose derivative vanishes at $$\theta = \pm1$$ with value $$\pm1/2$$. $$\blacksquare$$
::end

::ex{level="2" title="Example 5.3.6 (Reading a correlogram)"}
Three signatures:

- AR(1): $$\hat\rho(h)$$ decays geometrically, never quite reaching zero — a slow exponential decay.
- MA(1): $$\hat\rho(1)$$ is non-zero and $$\hat\rho(h)\approx0$$ for $$h\ge2$$ — a single spike.
- White noise: all $$\hat\rho(h)$$ inside the $$\pm1.96/\sqrt n$$ band.

In practice the identification is a first step; formal model selection compares information criteria across candidates, and the residuals of a good model should look like white noise.
::end

::ex{level="3" title="Example 5.3.7 (Why differencing removes a trend)"}
Let $$X_t = a + bt + Z_t$$ with $$Z_t$$ stationary. Then the first difference is
$$
\nabla X_t = X_t - X_{t-1} = b + (Z_t - Z_{t-1}),
$$
which has constant mean $$b$$ and autocovariance that of an MA(1) with $$\theta = -1$$: $$\gamma_\nabla(0) = 2\gamma_Z(0)$$, $$\gamma_\nabla(1) = -\gamma_Z(0)$$. So differencing converts a linear trend into a stationary series, at the cost of inflating the variance and introducing a unit-root MA structure. This is the algebraic reason first differences are the default remedy for trend.
::end

::warn{title="Common pitfall"}
Spurious regression: regressing one independent random walk on another produces apparently significant coefficients, because both series trend and the residuals are strongly autocorrelated. The $$t$$-statistics are invalid under dependence; the fix is to difference or to model the dependence explicitly. A second trap: the sample autocorrelation at large lags is biased towards zero (because fewer terms enter the sum), so do not interpret the tail of a correlogram as evidence of decaying dependence.
::end

::exercise{title="Exercise 5.3.1" level="1"}
For an AR(1) with $$\phi = 0.8$$ and $$\sigma^{2} = 1$$, compute $$\gamma(0)$$, $$\gamma(1)$$ and $$\rho(2)$$.
@@hint
$$\gamma(0) = \sigma^{2}/(1-\phi^{2})$$.
@@answer
$$\gamma(0) = 1/(1-0.64) = 2.7778$$; $$\gamma(1) = 0.8\cdot2.7778 = 2.2222$$; $$\rho(2) = 0.8^{2} = 0.64$$.
::end

::exercise{title="Exercise 5.3.2" level="2"}
Show that the AR(1) with $$|\phi|\ge1$$ has no stationary solution with finite variance.
@@hint
Iterate backwards: $$\Var X_t = \phi^{2}\Var X_{t-1}+\sigma^{2}$$.
@@answer
Stationarity would give a constant $$v = \Var X_t$$ satisfying $$v = \phi^{2}v+\sigma^{2}$$, i.e. $$v = \sigma^{2}/(1-\phi^{2})$$. For $$|\phi|\ge1$$ this is infinite or negative, so no finite stationary variance exists. Iterating forward instead shows the process explodes: $$\Var X_t = \phi^{2t}\Var X_0 + \sigma^{2}\sum_{j<t}\phi^{2j}\to\infty$$.
::end

::exercise{title="Exercise 5.3.3" level="3"}
Derive the autocovariance function of the AR(2) model $$X_t = \phi_1X_{t-1}+\phi_2X_{t-2}+\varepsilon_t$$ in terms of its roots, and state the stationarity condition.
@@hint
Yule–Walker equations: $$\gamma(h) = \phi_1\gamma(h-1)+\phi_2\gamma(h-2)$$ for $$h\ge1$$.
@@answer
The Yule–Walker equations follow by multiplying the recursion by $$X_{t-h}$$ and taking expectations, using $$\E[\varepsilon_tX_{t-h}] = 0$$ for $$h\ge1$$. With $$\gamma(0)$$ determined by the variance equation $$\gamma(0) = \phi_1\gamma(1)+\phi_2\gamma(2)+\sigma^{2}$$, the solution is a linear combination of powers of the roots of $$1-\phi_1z-\phi_2z^{2} = 0$$. Stationarity requires both roots to lie outside the unit circle, equivalently $$\phi_1+\phi_2<1$$, $$\phi_2-\phi_1<1$$, $$|\phi_2|<1$$. Complex roots give damped oscillatory autocovariances.
::end

::ref{book="TB1" sec="Ch. 4, §4 (Second order processes and covariance functions)"}
::ref{book="TB2" sec="Ch. 12 (Stochastic processes: preliminaries; stationary sequences)"}
