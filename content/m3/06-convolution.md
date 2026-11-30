---
title: Convolution
order: 6
slug: convolution
minutes: 50
kind: Techniques
blurb: The law of a sum, convolution of pmfs and densities, closure properties, and why sums stabilise.
objectives: Compute the convolution of two pmfs or two densities. || Prove the closure of the Poisson, binomial, gamma and normal families under addition. || Use generating functions as an alternative to direct convolution. || Interpret convolution as the distribution of a sum of independent variables.
prereqs: Topics 3.4–3.5; Topics 2.2–2.3 for the families.
---

# The distribution of a sum

Sums are the most important functions of several variables, because averages are sums divided by $$n$$ and because measurement error adds. The law of a sum of independent variables is the **convolution** of their laws.

::def{title="Definition 3.6.1 (Convolution)"}
For pmfs $$p$$ and $$q$$ on $$\mathbb{Z}$$, the **convolution** is
$$
(p * q)(k) = \sum_{j}p(j)\,q(k-j).
$$
For densities $$f$$ and $$g$$ on $$\mathbb{R}$$,
$$
(f * g)(z) = \int_{-\infty}^{\infty}f(x)\,g(z-x)\,\mathrm{d}x .
$$
::end

::thm{title="Theorem 3.6.2 (Sum of independent variables)"}
If $$X$$ and $$Y$$ are independent with pmfs $$p_X, p_Y$$ then $$X+Y$$ has pmf $$p_X * p_Y$$. If they have densities then $$X+Y$$ has density $$f_X * f_Y$$.
::end

::proof{title="Proof (discrete case)"}
$$\Prob(X+Y = k) = \sum_{j}\Prob(X = j, Y = k-j) = \sum_j \Prob(X=j)\Prob(Y=k-j)$$ by independence, which is the convolution. The continuous case is Theorem 3.4.1. $$\blacksquare$$
::end

::ex{level="2" title="Example 3.6.3 (Sum of two Poissons)"}
Let $$X\sim\Poi(\lambda_1)$$, $$Y\sim\Poi(\lambda_2)$$ be independent. Then
$$
\Prob(X+Y=k) = \sum_{j=0}^{k}e^{-\lambda_1}\frac{\lambda_1^{j}}{j!}e^{-\lambda_2}\frac{\lambda_2^{k-j}}{(k-j)!} = \frac{e^{-(\lambda_1+\lambda_2)}}{k!}\sum_{j=0}^{k}\binom{k}{j}\lambda_1^{j}\lambda_2^{k-j} = e^{-(\lambda_1+\lambda_2)}\frac{(\lambda_1+\lambda_2)^{k}}{k!},
$$
using the binomial theorem for the sum. So $$X+Y\sim\Poi(\lambda_1+\lambda_2)$$: the Poisson family is closed under addition, with rates adding.
::end

::ex{level="2" title="Example 3.6.4 (Sum of two binomials with the same $p$)"}
If $$X\sim\Bin(m,p)$$ and $$Y\sim\Bin(n,p)$$ are independent then $$X+Y\sim\Bin(m+n,p)$$. The combinatorial proof is immediate: $$X+Y$$ counts successes in $$m+n$$ independent trials with the same success probability. The algebraic proof uses Vandermonde's identity (Theorem 1.4.3) on the convolution sum. If the success probabilities differ the sum is *not* binomial — a common error.
::end

::thm{title="Theorem 3.6.5 (Gamma family is closed under addition)"}
If $$X\sim\Gam(\alpha_1,\lambda)$$ and $$Y\sim\Gam(\alpha_2,\lambda)$$ are independent with a **common rate** $$\lambda$$, then $$X+Y\sim\Gam(\alpha_1+\alpha_2,\lambda)$$.
::end

::proof{title="Proof"}
$$f_{X+Y}(z) = \frac{\lambda^{\alpha_1+\alpha_2}}{\Gamma(\alpha_1)\Gamma(\alpha_2)}\int_0^{z}x^{\alpha_1-1}(z-x)^{\alpha_2-1}\mathrm{d}x\,e^{-\lambda z}.$$
Substitute $$x = zt$$: the integral becomes $$z^{\alpha_1+\alpha_2-1}\int_0^1 t^{\alpha_1-1}(1-t)^{\alpha_2-1}\mathrm{d}t = z^{\alpha_1+\alpha_2-1}B(\alpha_1,\alpha_2)$$. Hence
$$
f_{X+Y}(z) = \frac{\lambda^{\alpha_1+\alpha_2}}{\Gamma(\alpha_1)\Gamma(\alpha_2)}B(\alpha_1,\alpha_2)z^{\alpha_1+\alpha_2-1}e^{-\lambda z} = \frac{\lambda^{\alpha_1+\alpha_2}}{\Gamma(\alpha_1+\alpha_2)}z^{\alpha_1+\alpha_2-1}e^{-\lambda z},
$$
using $$B(a,b) = \Gamma(a)\Gamma(b)/\Gamma(a+b)$$. This is the $$\Gam(\alpha_1+\alpha_2,\lambda)$$ density. $$\blacksquare$$
::end

::cor{title="Corollary 3.6.6 (Erlang and chi-square)"}
A sum of $$n$$ independent $$\Exp(\lambda)$$ variables is $$\Gam(n,\lambda)$$. A sum of independent $$\chi^{2}_{\nu_i}$$ variables is $$\chi^{2}_{\sum\nu_i}$$.
::end

::ex{level="3" title="Example 3.6.7 (Sum of two normals, by convolution)"}
Let $$X\sim\normal(\mu_1,\sigma_1^{2})$$, $$Y\sim\normal(\mu_2,\sigma_2^{2})$$ be independent. The convolution integral is
$$
f_{X+Y}(z) = \frac{1}{2\pi\sigma_1\sigma_2}\int_{-\infty}^{\infty}\exp\Big(-\frac{(x-\mu_1)^{2}}{2\sigma_1^{2}} - \frac{(z-x-\mu_2)^{2}}{2\sigma_2^{2}}\Big)\mathrm{d}x .
$$
The exponent is a quadratic in $$x$$; completing the square,
$$
\frac{(x-\mu_1)^{2}}{2\sigma_1^{2}} + \frac{(z-x-\mu_2)^{2}}{2\sigma_2^{2}} = \frac{(x - a)^{2}}{2s^{2}} + \frac{(z-\mu_1-\mu_2)^{2}}{2(\sigma_1^{2}+\sigma_2^{2})},
$$
where $$s^{2} = \sigma_1^{2}\sigma_2^{2}/(\sigma_1^{2}+\sigma_2^{2})$$ and $$a = s^{2}\big(\mu_1/\sigma_1^{2} + (z-\mu_2)/\sigma_2^{2}\big)$$. The integral of the Gaussian in $$x$$ is $$s\sqrt{2\pi}$$, and the constants combine to
$$
f_{X+Y}(z) = \frac{1}{\sqrt{2\pi(\sigma_1^{2}+\sigma_2^{2})}}\exp\Big(-\frac{(z-\mu_1-\mu_2)^{2}}{2(\sigma_1^{2}+\sigma_2^{2})}\Big).
$$
So sums of independent normals are normal, with means and variances adding. The same conclusion follows instantly from moment generating functions (Topic 3.8) — which is the point of having them. $$\blacksquare$$
::end

::ex{level="2" title="Example 3.6.8 (Sum of a random number of variables)"}
If $$N$$ is a non-negative integer-valued variable independent of i.i.d. $$X_i$$, the sum $$S_N = X_1+\cdots+X_N$$ (with $$S_0 = 0$$) has
$$
\E[S_N] = \E N\,\E X_1,\qquad \Var(S_N) = \E N\,\Var X_1 + (\E X_1)^{2}\Var N .
$$
The second is the law of total variance (Topic 4.1) applied to $$\Var(S_N \given N) = N\Var X_1$$. These are **Wald's identities**, and they are the reason an insurance portfolio's aggregate claim has variance driven by both claim-size variability and claim-count variability.
::end

::remark{title="Convolution and stability"}
Convolution is the operation behind every statement of the form "sums of this family stay in this family". The families closed under convolution — Poisson, binomial (fixed $$p$$), gamma (fixed rate), normal, Cauchy, negative binomial (fixed $$p$$) — are called **stable** or **infinitely divisible** as appropriate, and they are exactly the ones that can appear as limits of sums. That is not a coincidence: it is the content of the central limit theorem and its relatives.
::end

::warn{title="Common pitfall"}
Convolution applies to *independent* sums. For dependent variables the joint density is needed, and the convolution formula fails. A second trap: the support of the convolution is the Minkowski sum of the supports, so the limits of integration must reflect it — integrating from $$-\infty$$ to $$\infty$$ blindly is fine only when the densities vanish outside the region anyway.
::end

::exercise{title="Exercise 3.6.1" level="1"}
$$X\sim\Bin(3,0.5)$$, $$Y\sim\Bin(2,0.5)$$ independent. Find the pmf of $$X+Y$$.
@@hint
It is $$\Bin(5,0.5)$$.
@@answer
$$\Bin(5,0.5)$$: probabilities $$\frac{1}{32}(1,5,10,10,5,1)$$ for $$k=0,\dots,5$$.
::end

::exercise{title="Exercise 3.6.2" level="2"}
$$X,Y$$ independent $$\Unif(0,1)$$. Find the density of $$X+Y+Z$$ for a third independent uniform $$Z$$, and sketch it.
@@hint
Convolve the triangular density with the uniform.
@@answer
For $$0\le s\le1$$: $$f(s) = s^{2}/2$$; for $$1<s\le2$$: $$f(s) = \frac34 - (s-\frac32)^{2}$$; for $$2<s\le3$$: $$f(s) = (3-s)^{2}/2$$. This is the quadratic B-spline, symmetric about $$3/2$$, with peak $$3/4$$.
::end

::exercise{title="Exercise 3.6.3" level="3"}
Show that if $$X\sim\Gam(\alpha_1,\lambda_1)$$ and $$Y\sim\Gam(\alpha_2,\lambda_2)$$ with $$\lambda_1\ne\lambda_2$$ then $$X+Y$$ is not gamma, by computing its moment generating function (Topic 3.8) and showing it is not of gamma form.
@@hint
The mgf of a gamma is $$(\lambda/(\lambda-t))^{\alpha}$$; the product of two such is not of that form.
@@answer
$$M_{X+Y}(t) = \big(\frac{\lambda_1}{\lambda_1-t}\big)^{\alpha_1}\big(\frac{\lambda_2}{\lambda_2-t}\big)^{\alpha_2}$$. A gamma mgf has the form $$(\lambda/(\lambda-t))^{\alpha}$$, a single power of a single linear factor. The product has two distinct poles at $$t=\lambda_1,\lambda_2$$, so it cannot equal such an expression. Hence the sum of gammas with different rates is not gamma; its density is a mixture of the two gamma shapes.
::end

::ref{book="TB3" sec="Ch. 4, §4.3 (Functions of Several Random Variables: sums and convolutions)"}
::ref{book="TB2" sec="Ch. 4, §4 (Generating functions and sums); Ch. 3, §4.5 (Poisson theorem)"}
