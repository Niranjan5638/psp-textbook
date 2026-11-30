---
title: Characteristic Functions
order: 9
slug: characteristic-functions
minutes: 55
kind: Theory
blurb: The complex-valued transform that always exists, its properties, inversion, continuity and role in limit theorems.
objectives: Define the characteristic function and prove its basic properties. || Compute characteristic functions of the standard families. || State the inversion and continuity theorems and explain what they give. || Use characteristic functions to prove limit theorems.
prereqs: Topics 3.8; complex numbers and Euler's formula.
---

# Replacing $e^{tX}$ by $e^{itX}$

The mgf fails whenever the tails are heavy. Replacing the real exponential by a complex one of modulus one fixes the problem: $$|e^{itX}| = 1$$, so the expectation always exists. The price is that the transform is complex-valued and its analytic properties are subtler. The reward is a tool that applies to every distribution.

::def{title="Definition 3.9.1 (Characteristic function)"}
The **characteristic function** of a random variable $$X$$ is
$$
\varphi_X(t) = \E\big[e^{itX}\big] = \E[\cos(tX)] + i\,\E[\sin(tX)],\qquad t\in\mathbb{R}.
$$
::end

Because $$|e^{itX}| = 1$$ and $$\Prob$$ has total mass one, the expectation exists for every $$t$$ and every distribution — this is the decisive advantage over the mgf.

::prop{title="Proposition 3.9.2 (Basic properties)"}
For every random variable:

1. $$\varphi(0) = 1$$ and $$|\varphi(t)|\le 1$$ for all $$t$$;
2. $$\varphi(-t) = \overline{\varphi(t)}$$;
3. $$\varphi$$ is uniformly continuous on $$\mathbb{R}$$;
4. $$\varphi_{aX+b}(t) = e^{itb}\varphi_X(at)$$;
5. if $$X$$ and $$Y$$ are independent, $$\varphi_{X+Y} = \varphi_X\varphi_Y$$.
::end

::proof{title="Proof"}
(1) $$\varphi(0) = \E[1] = 1$$, and $$|\E[e^{itX}]| \le \E|e^{itX}| = 1$$.

(2) Conjugate the definition and use $$\overline{e^{itX}} = e^{-itX}$$.

(3) For $$h\to0$$,
$$
|\varphi(t+h)-\varphi(t)| \le \E\big|e^{itX}\big|\,\big|e^{ihX}-1\big| = \E\big|e^{ihX}-1\big| ,
$$
which does not depend on $$t$$; and $$\E|e^{ihX}-1|\to0$$ as $$h\to0$$ by dominated convergence (the integrand is bounded by 2 and tends to 0 pointwise).

(4) $$\E[e^{it(aX+b)}] = e^{itb}\E[e^{i(ta)X}]$$.

(5) Factorise as in Theorem 3.8.5, using $$|e^{itX_i}|=1$$ so no integrability issue arises. $$\blacksquare$$
::end

::ex{level="2" title="Example 3.9.3 (Characteristic functions of the standard families)"}
$$
\begin{aligned}
&\Bernoulli(p): && \varphi(t) = 1-p+pe^{it};\\
&\Bin(n,p): && \varphi(t) = (1-p+pe^{it})^{n};\\
&\Poi(\lambda): && \varphi(t) = \exp\big(\lambda(e^{it}-1)\big);\\
&\Unif(a,b): && \varphi(t) = \frac{e^{itb}-e^{ita}}{it(b-a)};\\
&\Exp(\lambda): && \varphi(t) = \frac{\lambda}{\lambda-it};\\
&\normal(\mu,\sigma^{2}): && \varphi(t) = \exp\big(i\mu t - \tfrac12\sigma^{2}t^{2}\big);\\
&\Gam(\alpha,\lambda): && \varphi(t) = \Big(\frac{\lambda}{\lambda-it}\Big)^{\alpha}.
\end{aligned}
$$
::end

::proof{title="Derivation for the normal (the Gaussian integral with a complex shift)"}
For $$Z\sim\normal(0,1)$$,
$$
\varphi_Z(t) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}e^{itz}e^{-z^{2}/2}\mathrm{d}z
= e^{-t^{2}/2}\cdot\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}e^{-(z-it)^{2}/2}\mathrm{d}z .
$$
The remaining integral equals $$1$$ by shifting the contour in the complex plane (the integrand is entire and decays in the imaginary direction), so $$\varphi_Z(t) = e^{-t^{2}/2}$$. For $$X = \mu+\sigma Z$$, property (4) gives the stated form. Note the sign in the exponent: $$-t^{2}/2$$, not $$+t^{2}/2$$ as for the mgf. $$\blacksquare$$
::end

::thm{title="Theorem 3.9.4 (Inversion)"}
If $$\varphi$$ is the characteristic function of $$X$$ and $$F$$ its distribution function, then at every continuity point $$a<b$$ of $$F$$,
$$
F(b) - F(a) = \lim_{T\to\infty}\frac{1}{2\pi}\int_{-T}^{T}\frac{e^{-ita}-e^{-itb}}{it}\,\varphi(t)\,\mathrm{d}t .
$$
If $$\varphi$$ is integrable then $$X$$ has a continuous density
$$
f(x) = \frac{1}{2\pi}\int_{-\infty}^{\infty}e^{-itx}\varphi(t)\,\mathrm{d}t .
$$
::end

::proof{title="Proof sketch"}
Insert the definition $$\varphi(t) = \int e^{itx}\mathrm{d}F(x)$$ and interchange the order of integration; the inner integral over $$t$$ becomes
$$
\frac{1}{2\pi}\int_{-T}^{T}\frac{e^{it(x-a)}-e^{it(x-b)}}{it}\mathrm{d}t,
$$
which converges to $$1$$ for $$a<x<b$$, to $$0$$ outside $$[a,b]$$, and to a half-value at the endpoints — this is the Dirichlet integral. The dominated convergence theorem then gives the stated limit. For the density statement, integrability of $$\varphi$$ allows differentiating under the integral sign. $$\blacksquare$$
::end

::thm{title="Theorem 3.9.5 (Uniqueness and continuity, Lévy)"}
The characteristic function determines the distribution uniquely: if $$\varphi_X = \varphi_Y$$ then $$F_X = F_Y$$. Moreover, if $$\varphi_n(t)\to\varphi(t)$$ for every $$t$$ and $$\varphi$$ is continuous at $$0$$, then $$\varphi$$ is the characteristic function of some random variable $$X$$ and $$X_n \xrightarrow{d} X$$.
::end

::proof{title="Proof sketch"}
Uniqueness follows from the inversion formula, which recovers $$F(b)-F(a)$$ from $$\varphi$$; two distributions with the same $$\varphi$$ therefore agree on every interval, hence on the Borel sets they generate. The continuity theorem (Lévy's continuity theorem) is deeper: tightness of the family $$\{X_n\}$$ follows from continuity of the limit at $$0$$, and Prokhorov's theorem then extracts a convergent subsequence whose limit must have characteristic function $$\varphi$$; uniqueness forces the whole sequence to converge. The details belong to a graduate course in weak convergence. $$\blacksquare$$
::end

::ex{level="3" title="Example 3.9.6 (Central limit theorem via characteristic functions)"}
Let $$X_i$$ be i.i.d. with mean $$\mu$$, variance $$\sigma^{2}$$, and let $$Z_n = \frac{1}{\sigma\sqrt{n}}\sum_{i=1}^{n}(X_i-\mu)$$. Expand the characteristic function of the centred variable $$Y_i = (X_i-\mu)/\sigma$$:
$$
\varphi_Y(t) = 1 - \frac{t^{2}}{2} + o(t^{2}) \qquad (t\to0),
$$
which follows from $$\varphi_Y(t) = 1 + it\E Y - \frac{t^{2}}{2}\E[Y^{2}] + o(t^{2})$$ and $$\E Y = 0$$, $$\E[Y^{2}] = 1$$. Then
$$
\varphi_{Z_n}(t) = \Big[\varphi_Y\Big(\frac{t}{\sqrt{n}}\Big)\Big]^{n} = \Big[1 - \frac{t^{2}}{2n} + o\Big(\frac{1}{n}\Big)\Big]^{n}\longrightarrow e^{-t^{2}/2},
$$
the characteristic function of the standard normal. By Lévy's continuity theorem, $$Z_n\xrightarrow{d}\normal(0,1)$$. This is the standard proof of the central limit theorem, completed in Topic 4.9 with the error estimates. $$\blacksquare$$
::end

::remark{title="Which transform to use"}
Use the mgf when it exists on a neighbourhood of zero: it is real, easier to differentiate, and gives moment bounds (Chernoff). Use the characteristic function when the mgf does not exist, when working with lattice distributions and local limit theorems, or when proving convergence in distribution — the continuity theorem has no mgf counterpart that is as clean, because convergence of mgfs requires more than pointwise convergence.
::end

::warn{title="Common pitfall"}
Pointwise convergence of characteristic functions is not enough unless the limit is continuous at zero. The classic failure: $$X_n$$ uniform on $$\{-n,\dots,n\}$$ scaled appropriately has $$\varphi_n(t)\to 1$$ for each fixed $$t$$, but the limit is not a characteristic function (it would correspond to a point mass at infinity). The continuity hypothesis at $$0$$ is exactly what rules this out.
::end

::exercise{title="Exercise 3.9.1" level="1"}
Find the characteristic function of a variable taking values $$\pm1$$ with probability $$1/2$$ each.
@@hint
$$\E[e^{itX}] = \frac12(e^{it}+e^{-it})$$.
@@answer
$$\varphi(t) = \cos t$$. It is real and even, reflecting the symmetry of the distribution.
::end

::exercise{title="Exercise 3.9.2" level="2"}
Use characteristic functions to show that the sum of independent Cauchy variables is Cauchy, and that the average of $$n$$ Cauchy variables has the same law as one.
@@hint
$$\varphi(t) = e^{-|t|}$$ for the standard Cauchy.
@@answer
$$(\varphi(t))^{n} = e^{-n|t|}$$, the characteristic function of a Cauchy variable with scale $$n$$. The average $$\frac1n\sum X_i$$ has characteristic function $$\varphi(t/n)^{n} = e^{-n|t|/n} = e^{-|t|}$$, the same as a single standard Cauchy. This is the standard counterexample to the law of large numbers when the mean does not exist: averaging does not reduce the spread.
::end

::exercise{title="Exercise 3.9.3" level="3"}
Let $$X\sim\Poi(\lambda)$$. Show that $$(X-\lambda)/\sqrt{\lambda}\xrightarrow{d}\normal(0,1)$$ as $$\lambda\to\infty$$, using characteristic functions.
@@hint
Expand $$\log\varphi(t/\sqrt\lambda)$$ for the centred, scaled variable.
@@answer
$$\varphi_X(t) = \exp(\lambda(e^{it}-1))$$. For $$Y_\lambda = (X-\lambda)/\sqrt\lambda$$, $$\varphi_{Y_\lambda}(t) = e^{-it\sqrt\lambda}\exp\big(\lambda(e^{it/\sqrt\lambda}-1)\big)$$. Expanding $$e^{iu} = 1+iu-u^{2}/2+O(u^{3})$$ with $$u = t/\sqrt\lambda$$, the exponent becomes
$$
-it\sqrt\lambda + \lambda\Big(\frac{it}{\sqrt\lambda} - \frac{t^{2}}{2\lambda} + O(\lambda^{-3/2})\Big) = -\frac{t^{2}}{2} + O(\lambda^{-1/2}) \to -\frac{t^{2}}{2},
$$
so $$\varphi_{Y_\lambda}(t)\to e^{-t^{2}/2}$$, the standard normal characteristic function; Lévy's theorem gives the conclusion.
::end

::ref{book="TB3" sec="Ch. 3, §3.2 (Generating Functions); Ch. 7, §7.1 and §7.6 (Modes of convergence; the CLT)"}
::ref{book="TB2" sec="Ch. 9 (The Central Limit Theorem for independent random variables)"}
