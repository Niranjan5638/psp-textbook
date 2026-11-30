---
title: Jacobian Determinant and Change of Variables
order: 5
slug: jacobian-and-change-of-variables
minutes: 55
kind: Theory
blurb: The multivariable change-of-variables theorem, Jacobian matrices, linear maps and polar coordinates.
objectives: Compute the Jacobian matrix and determinant of a transformation. || State and apply the change-of-variables formula for densities. || Handle transformations of random vectors including linear maps. || Use polar coordinates to derive the normal and Rayleigh densities.
prereqs: Topics 3.4; multivariable calculus (partial derivatives, determinants, polar coordinates).
---

# Why a determinant appears

In one dimension, stretching an interval by a factor $$|h'(y)|$$ changes its length by that factor, so the density must be divided by it. In $$n$$ dimensions a linear map stretches volumes by the absolute value of its determinant. The Jacobian matrix is the local linearisation of a nonlinear map, and its determinant is the local volume-scaling factor. That is the entire content of the change-of-variables formula.

::def{title="Definition 3.5.1 (Jacobian matrix and determinant)"}
Let $$g : \mathbb{R}^{n}\to\mathbb{R}^{n}$$, $$g = (g_1,\dots,g_n)$$, be continuously differentiable. Its **Jacobian matrix** at $$\mathbf{x}$$ is
$$
J_g(\mathbf{x}) = \begin{pmatrix}
\dfrac{\partial g_1}{\partial x_1} & \cdots & \dfrac{\partial g_1}{\partial x_n}\\
\vdots & & \vdots\\
\dfrac{\partial g_n}{\partial x_1} & \cdots & \dfrac{\partial g_n}{\partial x_n}
\end{pmatrix},
$$
and its **Jacobian** (determinant) is $$\det J_g(\mathbf{x})$$, written $$\frac{\partial(g_1,\dots,g_n)}{\partial(x_1,\dots,x_n)}$$.
::end

::thm{title="Theorem 3.5.2 (Change of variables for densities)"}
Let $$\mathbf{X}$$ have joint density $$f_{\mathbf{X}}$$ supported on an open set $$U$$, and let $$g : U \to V$$ be a bijection, continuously differentiable, with continuously differentiable inverse. Then $$\mathbf{Y} = g(\mathbf{X})$$ has density
$$
f_{\mathbf{Y}}(\mathbf{y}) = f_{\mathbf{X}}\big(g^{-1}(\mathbf{y})\big)\,\Big|\det J_{g^{-1}}(\mathbf{y})\Big|, \qquad \mathbf{y}\in V,
$$
and zero outside $$V$$.
::end

::proof{title="Proof (for a linear map, and the general idea)"}
*Linear case.* If $$g(\mathbf{x}) = A\mathbf{x}$$ with $$A$$ invertible, then for a Borel set $$B$$,
$$
\Prob(\mathbf{Y}\in B) = \Prob(\mathbf{X}\in A^{-1}B) = \int_{A^{-1}B}f_{\mathbf{X}}(\mathbf{x})\,\mathrm{d}\mathbf{x} = \int_{B}f_{\mathbf{X}}(A^{-1}\mathbf{y})\,|\det A^{-1}|\,\mathrm{d}\mathbf{y},
$$
by the linear change-of-variables formula for Lebesgue integrals. So the density is $$f_{\mathbf{X}}(A^{-1}\mathbf{y})|\det A|^{-1}$$.

*Nonlinear case.* Approximate $$g$$ near each point by its derivative; the local volume distortion is $$|\det J_g|$$, and the errors are of smaller order. Summing over a fine partition and passing to the limit gives the formula, which is the standard substitution theorem for multiple integrals with $$J_{g^{-1}}(\mathbf{y}) = [J_g(g^{-1}(\mathbf{y}))]^{-1}$$. A complete proof is in any treatment of multivariable integration. $$\blacksquare$$
::end

::ex{level="2" title="Example 3.5.3 (Linear transformation of a normal vector)"}
Let $$\mathbf{X}\sim\normal(\boldsymbol\mu,\Sigma)$$ with density
$$
f(\mathbf{x}) = \frac{1}{(2\pi)^{n/2}(\det\Sigma)^{1/2}}\exp\Big(-\tfrac12(\mathbf{x}-\boldsymbol\mu)^{\top}\Sigma^{-1}(\mathbf{x}-\boldsymbol\mu)\Big),
$$
and let $$\mathbf{Y} = A\mathbf{X} + \mathbf{b}$$ with $$A$$ invertible. Then $$g^{-1}(\mathbf{y}) = A^{-1}(\mathbf{y}-\mathbf{b})$$ and $$|\det J_{g^{-1}}| = |\det A|^{-1}$$. Substituting and using $$(A^{-1})^{\top}\Sigma^{-1}A^{-1} = (A\Sigma A^{\top})^{-1}$$,
$$
f_{\mathbf{Y}}(\mathbf{y}) = \frac{1}{(2\pi)^{n/2}(\det(A\Sigma A^{\top}))^{1/2}}\exp\Big(-\tfrac12(\mathbf{y}-A\boldsymbol\mu-\mathbf{b})^{\top}(A\Sigma A^{\top})^{-1}(\mathbf{y}-A\boldsymbol\mu-\mathbf{b})\Big).
$$
Hence affine maps preserve multivariate normality, with mean $$A\boldsymbol\mu+\mathbf{b}$$ and covariance $$A\Sigma A^{\top}$$.
::end

::ex{level="3" title="Example 3.5.4 (Polar coordinates: Box–Muller, derived)"}
Let $$X,Y$$ be independent standard normals. Put $$X = R\cos\Theta$$, $$Y = R\sin\Theta$$ with $$R\ge0$$, $$\Theta\in[0,2\pi)$$. The inverse map is $$r = \sqrt{x^{2}+y^{2}}$$, $$\theta = \arctan(y/x)$$, and the Jacobian of $$(r,\theta)\mapsto(x,y)$$ is
$$
\det\begin{pmatrix}\cos\theta & -r\sin\theta\\ \sin\theta & r\cos\theta\end{pmatrix} = r .
$$
The joint density of $$(X,Y)$$ is $$\frac{1}{2\pi}e^{-(x^{2}+y^{2})/2}$$, so
$$
f_{R,\Theta}(r,\theta) = \frac{1}{2\pi}e^{-r^{2}/2}\,r,\qquad r\ge0,\ 0\le\theta<2\pi .
$$
This factorises as $$(re^{-r^{2}/2})$$ times $$(1/2\pi)$$: the angle is uniform and independent of the radius, and $$R$$ has the Rayleigh density. Since $$\Prob(R\le r) = 1-e^{-r^{2}/2}$$, we have $$R^{2}\sim\Exp(1/2)$$, so $$R = \sqrt{-2\ln U}$$ with $$U$$ uniform. Combined with a uniform angle this is the **Box–Muller algorithm**: two uniforms give two independent standard normals. The derivation is a change of variables, nothing more.
::end

::ex{level="2" title="Example 3.5.5 (Sum and difference: a linear map with determinant 2)"}
Let $$(X,Y)$$ have density $$f$$, and set $$S = X+Y$$, $$D = X-Y$$. The map $$(x,y)\mapsto(s,d)$$ has matrix $$\begin{pmatrix}1&1\\1&-1\end{pmatrix}$$ with determinant $$-2$$. Its inverse is $$x = (s+d)/2$$, $$y = (s-d)/2$$, with Jacobian determinant $$1/2$$ in absolute value. Hence
$$
f_{S,D}(s,d) = \frac12 f\Big(\frac{s+d}{2},\frac{s-d}{2}\Big).
$$
For independent standard normals this becomes
$$
f_{S,D}(s,d) = \frac{1}{4\pi}\exp\Big(-\frac{(s+d)^{2}+(s-d)^{2}}{8}\Big) = \frac{1}{4\pi}e^{-s^{2}/4}e^{-d^{2}/4},
$$
so $$S$$ and $$D$$ are independent $$\normal(0,2)$$ variables — a fact used constantly in the analysis of paired data.
::end

::warn{title="Common pitfall"}
Three errors dominate. (1) Using the Jacobian of the forward map instead of the inverse: the correct factor is $$|\det J_{g^{-1}}|$$, evaluated at the inverse image. (2) Forgetting the absolute value, which matters when the determinant is negative. (3) Applying the formula to a map that is not a bijection on the support, for instance $$(X,Y)\mapsto(X^{2},Y)$$ on a symmetric support; then the domain must be split into pieces on which the map is one-to-one, and the pieces added. A quick check: the resulting density must integrate to one over its support.
::end

::exercise{title="Exercise 3.5.1" level="1"}
Let $$(X,Y)$$ be uniform on the unit square and $$(U,V) = (X+Y,\ X)$$. Find the joint density of $$(U,V)$$ and its support.
@@hint
$$x = v$$, $$y = u-v$$; determinant $$1$$.
@@answer
$$f_{U,V}(u,v) = 1$$ on $$0<v<1$$, $$0<u-v<1$$, i.e. the parallelogram $$v<u<v+1$$; zero elsewhere. The area is 1, as it must be.
::end

::exercise{title="Exercise 3.5.2" level="2"}
$$X,Y$$ independent $$\Exp(\lambda)$$. Find the joint density of $$(U,V) = (X+Y,\ X/(X+Y))$$ and show the two are independent.
@@hint
$$x = uv$$, $$y = u(1-v)$$; Jacobian determinant $$u$$.
@@answer
$$f_{U,V}(u,v) = \lambda^{2}e^{-\lambda u}\,u$$ on $$u>0$$, $$0<v<1$$, which factorises into $$\Gam(2,\lambda)$$ in $$u$$ and $$\Unif(0,1)$$ in $$v$$. Hence the total and the proportion are independent — the basis of the "competing exponentials" decomposition used for Markov chains.
::end

::exercise{title="Exercise 3.5.3" level="3"}
Let $$X,Y$$ be independent $$\normal(0,1)$$. Find the density of $$Z = X/Y$$ and identify it.
@@hint
Use the quotient formula or transform to $$(Z,Y)$$ with Jacobian $$|y|$$.
@@answer
$$f_Z(z) = \int_0^\infty y\cdot\frac{1}{2\pi}e^{-y^{2}(1+z^{2})/2}\mathrm{d}y\cdot 2$$ (both signs of $$y$$) $$= \frac{1}{\pi(1+z^{2})}$$: the standard Cauchy density. So the ratio of two independent normals is Cauchy — heavy-tailed, with no mean, and the reason ratio estimators have no finite variance.
::end

::ref{book="TB3" sec="Ch. 4, §4.3 (Functions of Several Random Variables: the Jacobian method)"}
::ref{book="TB2" sec="Ch. 10, §2 (Linear transformations and the multivariate normal)"}
