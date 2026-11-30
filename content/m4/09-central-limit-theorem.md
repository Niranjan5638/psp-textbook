---
title: Central Limit Theorem
order: 9
slug: central-limit-theorem
minutes: 60
kind: Theory
blurb: The classical CLT, its proof by characteristic functions, Lindeberg–Feller, and applications.
objectives: State the central limit theorem and its hypotheses. || Prove it by characteristic functions. || Apply it to sums, averages and binomial counts with continuity correction. || State the Lindeberg–Feller condition for non-identically distributed summands.
prereqs: Topics 3.9, 4.4 and 4.7.
---

# Why the normal law is everywhere

The strong law says where the average goes. The central limit theorem says how it fluctuates on the way. Together they give the two-term description of a sample mean: $$\bar X_n \approx \mu + \sigma Z/\sqrt n$$ with $$Z$$ standard normal. This is the single most used theorem in applied probability.

::thm{title="Theorem 4.9.1 (Central limit theorem, Lindeberg–Lévy)"}
Let $$X_1,X_2,\dots$$ be independent and identically distributed with $$\E X_1 = \mu$$ and $$0<\Var X_1 = \sigma^{2}<\infty$$. Then
$$
Z_n = \frac{\sqrt n\,(\bar X_n - \mu)}{\sigma} = \frac{1}{\sigma\sqrt n}\sum_{i=1}^{n}(X_i - \mu) \ \dto\ \normal(0,1).
$$
Equivalently, for every $$x$$,
$$
\Prob(Z_n \le x) \longrightarrow \Phi(x) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{x}e^{-t^{2}/2}\,\mathrm{d}t .
$$
::end

::proof{title="Proof (characteristic functions)"}
Let $$Y_i = (X_i-\mu)/\sigma$$, so $$\E Y_i = 0$$, $$\E[Y_i^{2}] = 1$$. Expand the characteristic function of $$Y_1$$ at small $$t$$. Since $$\E[Y_1^{2}]<\infty$$, Taylor's theorem with a second-order remainder gives
$$
\varphi_Y(t) = 1 + it\E Y_1 - \frac{t^{2}}{2}\E[Y_1^{2}] + o(t^{2}) = 1 - \frac{t^{2}}{2} + o(t^{2}),\qquad t\to0 .
$$
Now $$Z_n = \frac{1}{\sqrt n}\sum_{i=1}^{n}Y_i$$, so by independence
$$
\varphi_{Z_n}(t) = \Big[\varphi_Y\Big(\frac{t}{\sqrt n}\Big)\Big]^{n} = \Big[1 - \frac{t^{2}}{2n} + o\Big(\frac{1}{n}\Big)\Big]^{n}.
$$
Taking logarithms, $$n\log\big(1 - \frac{t^{2}}{2n}+o(1/n)\big) = n\big(-\frac{t^{2}}{2n}+o(1/n)\big) \to -\frac{t^{2}}{2}$$, so $$\varphi_{Z_n}(t)\to e^{-t^{2}/2}$$ for each fixed $$t$$. This is the characteristic function of $$\normal(0,1)$$ (Example 3.9.3), and it is continuous at $$0$$, so Lévy's continuity theorem (Theorem 3.9.5) gives $$Z_n \dto \normal(0,1)$$. $$\blacksquare$$
::end

::ex{level="2" title="Example 4.9.2 (Binomial counts)"}
If $$X\sim\Bin(n,p)$$ then $$X$$ is a sum of $$n$$ independent Bernoulli($$p$$) variables, so
$$
\frac{X - np}{\sqrt{np(1-p)}} \ \dto\ \normal(0,1).
$$
Numerically, for $$n = 100$$, $$p = 0.4$$: $$\Prob(X \le 45)$$ is approximated by
$$
\Phi\Big(\frac{45.5 - 40}{\sqrt{24}}\Big) = \Phi(1.1227) \approx 0.8693,
$$
where the continuity correction uses $$45.5$$ because $$X$$ is integer-valued. The exact value is $$0.8699$$: the error is $$0.0006$$.
::end

::ex{level="2" title="Example 4.9.3 (Sample mean of an exponential)"}
Let $$X_i\sim\Exp(2)$$, so $$\mu = 0.5$$ and $$\sigma^{2} = 0.25$$. For $$n = 50$$, $$\Prob(\bar X_{50} > 0.6)$$ is approximated by
$$
\Prob\Big(Z > \frac{0.6-0.5}{0.5/\sqrt{50}}\Big) = \Prob(Z > 1.4142) \approx 0.0786 .
$$
A simulation with $$10{,}000$$ replications of $$\bar X_{50}$$ gives about $$0.079$$, in line with the theory. The distribution of $$\bar X_{50}$$ is close to normal but visibly right-skewed; the approximation is good in the centre and weaker in the far right tail, which is what Berry–Esseen (Topic 4.10) quantifies.
::end

::thm{title="Theorem 4.9.4 (Lindeberg–Feller theorem) — supplementary"}
Let $$X_{n1},\dots,X_{nn}$$ be independent with $$\E X_{ni} = 0$$, $$\sum_i \E[X_{ni}^{2}] = 1$$. If the **Lindeberg condition** holds, i.e. for every $$\varepsilon>0$$
$$
\sum_{i=1}^{n}\E\big[X_{ni}^{2}\indicator{|X_{ni}|>\varepsilon}\big] \longrightarrow 0,
$$
then $$\sum_i X_{ni}\dto\normal(0,1)$$. The condition is also necessary, in the sense that if the conclusion holds and the summands are asymptotically negligible then the Lindeberg condition must hold.
::end

::proof{title="Why the condition is the right one"}
The condition says that no single summand contributes a non-negligible share of the total variance. If it fails, one summand dominates and the limit is not normal — for instance, a single heavy-tailed variable swamps the sum, and the limit is that variable's own law. The classical i.i.d. case satisfies Lindeberg automatically because each summand has variance $$\approx 1/n$$ and the mass beyond $$\varepsilon$$ is controlled by integrability. The complete proof follows the characteristic-function argument with a Taylor expansion applied summand by summand. $$\blacksquare$$
::end

::remark{title="What the CLT does not say"}
Three cautions. First, it says nothing about the rate: the error is $$O(1/\sqrt n)$$ in distribution, quantified in Topic 4.10. Second, it requires finite variance; for heavy-tailed summands (Pareto with $$\alpha<2$$, Cauchy) the normalised sum converges to a stable law, not to the normal. Third, it is a statement about the *standardised* sum; the unstandardised sum $$\sum X_i$$ diverges, and the theorem is about the corrections of order $$\sqrt n$$.
::end

::warn{title="Common pitfall"}
Applying the CLT to a small sample of a skewed distribution can be badly wrong in the tails. For $$n = 10$$ exponential observations, the normal approximation to $$\Prob(\bar X_{10}>2\mu)$$ gives about $$0.0008$$, whereas the exact value is about $$0.0037$$ — a factor of four. The centre is fine; the tails are not. Use exact or simulation methods when tail probabilities matter, and always report the sample size.
::end

::exercise{title="Exercise 4.9.1" level="1"}
$$X_1,\dots,X_{100}$$ i.i.d. with mean $$5$$ and variance $$9$$. Approximate $$\Prob(\bar X > 5.5)$$.
@@hint
Standardise with $$\sigma/\sqrt n = 3/10$$.
@@answer
$$\Prob(Z > (5.5-5)/0.3) = \Prob(Z>1.667) \approx 0.0478$$.
::end

::exercise{title="Exercise 4.9.2" level="2"}
A die is rolled 180 times. Approximate the probability that the sum exceeds 660. (Mean 3.5, variance $$35/12$$ per roll.)
@@hint
Sum has mean $$630$$ and variance $$180\cdot35/12 = 525$$; use continuity correction.
@@answer
$$\Prob(S>660) = \Prob(S\ge661) \approx \Prob\big(Z > \frac{660.5-630}{\sqrt{525}}\big) = \Prob(Z>1.331) \approx 0.0918$$.
::end

::exercise{title="Exercise 4.9.3" level="3"}
Let $$X_i$$ be i.i.d. with $$\E X_1 = 0$$, $$\E[X_1^{2}] = 1$$ and $$\E|X_1|^{3} = \rho<\infty$$. Show that the CLT holds and identify where the third moment is used in the Berry–Esseen bound.
@@hint
The CLT needs only the second moment; the third appears in the error estimate.
@@answer
The CLT follows from Theorem 4.9.1 with $$\mu=0$$, $$\sigma=1$$; the third moment is not needed for the limit, only for the rate. Berry–Esseen gives $$\sup_x|F_{Z_n}(x)-\Phi(x)|\le C\rho/\sqrt n$$, and its proof expands the characteristic function to third order, with the remainder controlled by $$\E|Y_1|^{3}$$. Without a third moment the rate can be arbitrarily slow, although the limit still holds.
::end

::ref{book="TB3" sec="Ch. 7, §7.6 (The Central Limit Theorem)"}
::ref{book="TB2" sec="Ch. 9 (The CLT for independent random variables)"}
