---
title: Joint Moments, Covariance and Correlation
order: 7
slug: joint-moments-covariance
minutes: 55
kind: Theory
blurb: Joint and mixed moments, covariance, correlation, the covariance matrix and the bivariate normal.
objectives: Compute joint and mixed moments from a joint law. || Prove the properties of covariance and the Cauchy–Schwarz bound on correlation. || Use the covariance matrix of a random vector and transform it under linear maps. || Work with the bivariate normal, including conditional means and variances.
prereqs: Topics 3.1–3.6; Module 2 moments.
---

# Measuring joint behaviour

The mean of a single variable describes its location; the variance describes its spread. To describe how two variables move together one needs a joint quantity. Covariance is the natural one, because it is the bilinear form that appears when the variance of a sum is expanded.

::def{title="Definition 3.7.1 (Joint and mixed moments, covariance)"}
For random variables $$X,Y$$ with finite second moments:
$$
\E[X^{m}Y^{n}] \ \text{is a \textbf{mixed moment}},\qquad
\Cov(X,Y) = \E\big[(X-\E X)(Y-\E Y)\big],
$$
and the **correlation coefficient** is
$$
\Corr(X,Y) = \rho_{XY} = \frac{\Cov(X,Y)}{\sqrt{\Var(X)\Var(Y)}} .
$$
::end

::prop{title="Proposition 3.7.2 (Computational forms and bilinearity)"}
$$
\Cov(X,Y) = \E[XY] - \E X\,\E Y,\qquad
\Cov(aX+b, cY+d) = ac\,\Cov(X,Y),
$$
and covariance is bilinear:
$$
\Cov\Big(\sum_i a_iX_i,\ \sum_j b_jY_j\Big) = \sum_{i,j}a_ib_j\Cov(X_i,Y_j).
$$
::end

::proof{title="Proof"}
Expanding, $$\E[(X-\mu_X)(Y-\mu_Y)] = \E[XY] - \mu_Y\E X - \mu_X\E Y + \mu_X\mu_Y = \E[XY]-\mu_X\mu_Y$$. The scaling identity follows from $$aX+b - \E(aX+b) = a(X-\mu_X)$$. Bilinearity follows by expanding the product of the centred sums and applying linearity of expectation, which requires no independence. $$\blacksquare$$
::end

::thm{title="Theorem 3.7.3 (Cauchy–Schwarz and the range of $\rho$)"}
$$|\Cov(X,Y)| \le \sqrt{\Var(X)\Var(Y)}$$, hence $$-1\le \rho_{XY}\le 1$$. Moreover $$\rho_{XY} = \pm1$$ if and only if $$Y = aX+b$$ almost surely for some constants with $$a \ne 0$$.
::end

::proof{title="Proof"}
Consider the non-negative quadratic in $$t$$:
$$
q(t) = \E\big[((X-\mu_X) + t(Y-\mu_Y))^{2}\big] = \Var X + 2t\Cov(X,Y) + t^{2}\Var Y \ge 0 .
$$
A quadratic that is non-negative for all real $$t$$ has discriminant at most zero: $$4\Cov^{2} - 4\Var X\Var Y \le 0$$, which is the bound. If $$|\rho| = 1$$ the discriminant vanishes, so $$q$$ has a real root $$t_0$$, and $$q(t_0) = \E[(X-\mu_X + t_0(Y-\mu_Y))^{2}] = 0$$ forces the squared term to vanish almost surely; rearranging gives $$X = \mu_X - t_0(Y-\mu_Y)$$ a.s., a linear relation. Conversely a linear relation gives equality. $$\blacksquare$$
::end

::ex{level="2" title="Example 3.7.4 (Covariance of a sum and its indicators)"}
Let $$X = \sum_{i=1}^{n}\indicator{A_i}$$ be the number of events that occur. Then
$$
\Var(X) = \sum_i \Var(\indicator{A_i}) + 2\sum_{i<j}\Cov(\indicator{A_i},\indicator{A_j}) = \sum_i p_i(1-p_i) + 2\sum_{i<j}\big(\Prob(A_i\cap A_j) - p_ip_j\big).
$$
For a binomial, independence kills the second term. For sampling *without* replacement the covariances are negative (a success uses up a success), which is why the hypergeometric variance $$np(1-p)\frac{N-n}{N-1}$$ is smaller than the binomial variance by the finite-population correction factor.
::end

# The covariance matrix

::def{title="Definition 3.7.5 (Covariance matrix)"}
For a random vector $$\mathbf{X} = (X_1,\dots,X_n)^{\top}$$ with finite second moments, the **covariance matrix** is $$\Sigma = (\sigma_{ij})$$ with $$\sigma_{ij} = \Cov(X_i,X_j)$$; equivalently $$\Sigma = \E[(\mathbf{X}-\boldsymbol\mu)(\mathbf{X}-\boldsymbol\mu)^{\top}]$$.
::end

::prop{title="Proposition 3.7.6 (Properties of $\Sigma$)"}
$$\Sigma$$ is symmetric and positive semi-definite: $$\mathbf{a}^{\top}\Sigma\mathbf{a} = \Var(\mathbf{a}^{\top}\mathbf{X}) \ge 0$$ for every $$\mathbf{a}$$. Under an affine map, $$\Cov(A\mathbf{X}+\mathbf{b}) = A\Sigma A^{\top}$$.
::end

::proof{title="Proof"}
Symmetry is clear. For the quadratic form,
$$
\mathbf{a}^{\top}\Sigma\mathbf{a} = \mathbf{a}^{\top}\E[(\mathbf{X}-\boldsymbol\mu)(\mathbf{X}-\boldsymbol\mu)^{\top}]\mathbf{a} = \E\big[(\mathbf{a}^{\top}(\mathbf{X}-\boldsymbol\mu))^{2}\big] = \Var(\mathbf{a}^{\top}\mathbf{X}) \ge 0 .
$$
For the transformation, $$\E[(A\mathbf{X}+\mathbf{b} - A\boldsymbol\mu-\mathbf{b})(\cdots)^{\top}] = A\E[(\mathbf{X}-\boldsymbol\mu)(\mathbf{X}-\boldsymbol\mu)^{\top}]A^{\top}$$. $$\blacksquare$$
::end

# The bivariate normal

::def{title="Definition 3.7.7 (Bivariate normal)"}
$$(X,Y)$$ is **bivariate normal** with parameters $$\mu_X,\mu_Y,\sigma_X^{2},\sigma_Y^{2},\rho$$ ($$|\rho|<1$$) if its density is
$$
f(x,y) = \frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^{2}}}\exp\Big(-\frac{1}{2(1-\rho^{2})}\Big[\frac{(x-\mu_X)^{2}}{\sigma_X^{2}} - \frac{2\rho(x-\mu_X)(y-\mu_Y)}{\sigma_X\sigma_Y} + \frac{(y-\mu_Y)^{2}}{\sigma_Y^{2}}\Big]\Big).
$$
::end

::thm{title="Theorem 3.7.8 (Conditional laws in the bivariate normal)"}
Under the bivariate normal law:
$$
Y\mid X=x \ \sim\ \normal\Big(\mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X),\ \sigma_Y^{2}(1-\rho^{2})\Big),
$$
and $$X,Y$$ are independent if and only if $$\rho = 0$$.
::end

::proof{title="Proof sketch with the key steps"}
The conditional density is $$f_{Y\mid X}(y\mid x) = f(x,y)/f_X(x)$$. The exponent of $$f(x,y)$$ is a quadratic in $$y$$; completing the square in $$y$$ separates it into a term in $$(y - \mu_Y - \rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X))^{2}$$ divided by $$2\sigma_Y^{2}(1-\rho^{2})$$, plus a remainder that depends only on $$x$$ and cancels against $$f_X(x)$$. What survives is the normal density with the stated mean and variance. If $$\rho = 0$$ the joint density factorises into the product of the two marginals, giving independence; conversely independence forces $$\rho=0$$ by Corollary 3.3.6. $$\blacksquare$$
::end

::remark{title="Why the bivariate normal is the exception"}
In general, zero correlation does not imply independence (Corollary 3.3.6). The bivariate normal is the standard counterexample to the counterexample: because its density is completely determined by the five parameters, $$\rho = 0$$ collapses the exponent into a sum of two separate terms, and independence follows. Do not generalise this to other families.
::end

::ex{level="3" title="Example 3.7.9 (Optimal linear prediction, previewed)"}
In the bivariate normal, the best predictor of $$Y$$ from $$X$$ in the mean-square sense is the conditional mean $$\mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(X-\mu_X)$$, and the residual variance is $$\sigma_Y^{2}(1-\rho^{2})$$. The fraction of variance explained is exactly $$\rho^{2}$$. This is the population version of the regression line, derived in Topic 4.3 for general distributions as the $$L^{2}$$ projection.
::end

::warn{title="Common pitfall"}
Covariance depends on units; correlation does not. A covariance of 500 may be strong or weak depending on the variances, which is why correlation is reported. But correlation measures only *linear* association: $$Y = X^{2}$$ with $$X$$ symmetric has $$\rho = 0$$ despite perfect dependence. And a correlation of $$0.9$$ does not mean "90% of the variation is explained" — that is $$\rho^{2} = 0.81$$.
::end

::exercise{title="Exercise 3.7.1" level="1"}
$$\Var(X)=4$$, $$\Var(Y)=9$$, $$\Cov(X,Y)=4$$. Find $$\Corr(X,Y)$$ and $$\Var(2X-Y)$$.
@@hint
$$\rho = 4/6$$; expand the variance.
@@answer
$$\rho = 4/\sqrt{36} = 2/3$$. $$\Var(2X-Y) = 4\Var X + \Var Y - 4\Cov(X,Y) = 16+9-16 = 9$$.
::end

::exercise{title="Exercise 3.7.2" level="2"}
Let $$X,Y$$ be independent standard normals and $$Z = X + Y$$. Find $$\Cov(X,Z)$$ and $$\Corr(X,Z)$$.
@@hint
$$\Cov(X,X+Y) = \Var X$$.
@@answer
$$\Cov(X,Z) = 1$$; $$\Var Z = 2$$; $$\Corr(X,Z) = 1/\sqrt2 \approx 0.7071$$.
::end

::exercise{title="Exercise 3.7.3" level="3"}
Show that if $$\Sigma$$ is positive definite then there is a matrix $$A$$ with $$A\Sigma A^{\top} = I$$, and deduce that a linear map turns any non-degenerate normal vector into one with independent standard normal components.
@@hint
Use the symmetric square root or the Cholesky factorisation.
@@answer
Since $$\Sigma$$ is symmetric positive definite, write $$\Sigma = LL^{\top}$$ (Cholesky) or $$\Sigma = \Sigma^{1/2}\Sigma^{1/2}$$ with $$\Sigma^{1/2}$$ symmetric. Take $$A = L^{-1}$$. Then $$A\Sigma A^{\top} = L^{-1}LL^{\top}L^{-\top} = I$$. By Proposition 3.7.6 the transformed vector has covariance $$I$$, and by Theorem 3.5.3 it is normal; a normal vector with diagonal covariance has independent components (Theorem 3.7.8), so its components are independent standard normals. This is the standard *whitening* transformation.
::end

::ref{book="TB3" sec="Ch. 4, §4.4 (Covariance, Correlation and Moments) and §5.3 (Bivariate and multivariate normal)"}
::ref{book="TB2" sec="Ch. 10, §1–§3 (Covariance analysis, the multivariate normal)"}
