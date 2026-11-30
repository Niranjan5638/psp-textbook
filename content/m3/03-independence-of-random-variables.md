---
title: Independence of Random Variables
order: 3
slug: independence-of-random-variables
minutes: 45
kind: Theory
blurb: Independence as factorisation of the joint law, criteria in terms of pmfs, densities and distribution functions, and what independence buys.
objectives: Define independence of random variables and test it from a joint law. || Show that independence is equivalent to factorisation of pmfs, densities or distribution functions. || Distinguish independence from zero correlation. || Use independence to factorise expectations and convolve distributions.
prereqs: Topics 3.1–3.2; Module 1 independence of events.
---

# Independence as a factorisation

Events are independent when their probabilities multiply. Random variables are independent when *every* pair of events they generate has that property, and the practical content is that the joint law factorises.

::def{title="Definition 3.3.1 (Independent random variables)"}
Random variables $$X_1,\dots,X_n$$ are **(mutually) independent** if for all Borel sets $$B_1,\dots,B_n$$,
$$
\Prob(X_1\in B_1,\dots,X_n\in B_n) = \prod_{i=1}^{n}\Prob(X_i\in B_i).
$$
::end

::thm{title="Theorem 3.3.2 (Equivalent criteria)"}
The following are equivalent for $$(X,Y)$$:

1. $$X$$ and $$Y$$ are independent;
2. $$F_{X,Y}(x,y) = F_X(x)F_Y(y)$$ for all $$x,y$$;
3. if discrete, $$p(x,y) = p_X(x)p_Y(y)$$ for all $$x,y$$;
4. if continuous, $$f(x,y) = f_X(x)f_Y(y)$$ almost everywhere.
::end

::proof{title="Proof (1) ⟺ (2) ⟺ (4)"}
(1)$$\Rightarrow$$(2): take $$B_1 = (-\infty,x]$$, $$B_2 = (-\infty,y]$$.

(2)$$\Rightarrow$$(1): the measures $$\mu(B_1\times B_2) = \Prob(X\in B_1, Y\in B_2)$$ and $$\nu(B_1\times B_2) = \Prob(X\in B_1)\Prob(Y\in B_2)$$ agree on rectangles, which form a $$\pi$$-system generating $$\mathcal{B}(\mathbb{R}^{2})$$; by the uniqueness theorem (Theorem 1.3.6) they agree on all Borel sets.

(1)$$\Rightarrow$$(4): for Borel $$A,B$$, $$\int_{A\times B}f = \Prob(X\in A,Y\in B) = \Prob(X\in A)\Prob(Y\in B) = \int_A f_X\int_B f_Y = \int_{A\times B}f_Xf_Y$$; since the two integrands have equal integrals over every rectangle, they agree almost everywhere.

(4)$$\Rightarrow$$(1): integrate the factorised density over a rectangle. The discrete case (3) is the same argument with sums. $$\blacksquare$$
::end

::ex{level="2" title="Example 3.3.3 (Testing independence from a density)"}
Let $$f(x,y) = 8xy$$ on $$0<x<y<1$$. From Example 3.2.3, $$f_X(x)f_Y(y) = 4x(1-x^{2})\cdot4y^{3}$$, which is not $$8xy$$. So the variables are dependent. The support already gives this away: the support is not a product set, so the joint density cannot factorise. A support that is not a rectangle in the coordinates is a sufficient condition for dependence (though a rectangular support does not guarantee independence).
::end

::ex{level="2" title="Example 3.3.4 (An independent pair on the unit square)"}
Let $$f(x,y) = 4xy$$ on $$(0,1)^{2}$$. Then $$f_X(x) = 2x$$ and $$f_Y(y) = 2y$$, and $$f = f_Xf_Y$$, so $$X$$ and $$Y$$ are independent, each with density $$2x$$. Here the support is a product and the density factorises.
::end

# What independence buys

::thm{title="Theorem 3.3.5 (Products of independent variables)"}
If $$X$$ and $$Y$$ are independent and $$g, h$$ are measurable with $$\E|g(X)|<\infty$$, $$\E|h(Y)|<\infty$$, then
$$
\E[g(X)h(Y)] = \E[g(X)]\,\E[h(Y)].
$$
::end

::proof{title="Proof (continuous case)"}
$$
\E[g(X)h(Y)] = \iint g(x)h(y)f(x,y)\,\mathrm{d}x\,\mathrm{d}y = \int g(x)f_X(x)\mathrm{d}x\int h(y)f_Y(y)\mathrm{d}y
$$
by Fubini, using the factorisation $$f = f_Xf_Y$$. The discrete case is the same with sums. $$\blacksquare$$
::end

::cor{title="Corollary 3.3.6 (Independent implies uncorrelated)"}
If $$X$$ and $$Y$$ are independent and have finite second moments then $$\Cov(X,Y) = 0$$. The converse is false.
::end

::proof{title="Proof and counterexample"}
$$\Cov(X,Y) = \E[XY]-\E X\E Y = \E X\E Y - \E X \E Y = 0$$ by Theorem 3.3.5. For the converse, let $$X\sim\Unif(-1,1)$$ and $$Y = X^{2}$$. Then $$\E X = 0$$ and $$\E[XY] = \E[X^{3}] = 0$$, so $$\Cov(X,Y)=0$$; but $$Y$$ is a deterministic function of $$X$$, so they are as dependent as possible. $$\blacksquare$$
::end

::warn{title="Common pitfall"}
Uncorrelated does not mean independent. Independence is a statement about the whole joint law; zero correlation is a statement about one number. The only common family in which the two coincide is the bivariate normal (Topic 3.7), and that equivalence is a special property, not a general principle.
::end

::thm{title="Theorem 3.3.7 (Independence of transformed variables)"}
If $$X_1,\dots,X_n$$ are independent and $$g_i$$ are measurable functions, then $$g_1(X_1),\dots,g_n(X_n)$$ are independent.
::end

::proof{title="Proof"}
$$\Prob(g_1(X_1)\in B_1,\dots) = \Prob(X_1\in g_1^{-1}(B_1),\dots) = \prod_i\Prob(X_i\in g_i^{-1}(B_i)) = \prod_i\Prob(g_i(X_i)\in B_i)$$, using independence of the $$X_i$$ and the measurability of the preimages. $$\blacksquare$$
::end

::ex{level="3" title="Example 3.3.8 (A construction that looks independent but is not)"}
Let $$U,V$$ be independent $$\Unif(0,1)$$ and set
$$
X = U,\qquad Y = (U + V)\bmod 1 .
$$
Then $$Y\sim\Unif(0,1)$$ (for each $$u$$, adding $$u$$ modulo one rotates the uniform law onto itself), and one can check that $$(X,Y)$$ is uniform on the unit square: the map $$(u,v)\mapsto (u, (u+v)\bmod1)$$ has Jacobian $$1$$ and is a bijection up to null sets. So here $$X$$ and $$Y$$ *are* independent, despite $$Y$$ being built from $$X$$. Contrast with $$Y = (U + U)\bmod1 = 2U \bmod 1$$, which is uniform but perfectly dependent on $$X$$. Uniform marginals plus a measure-preserving transformation is not enough for independence; the joint law must be checked.
::end

# Independence of collections

For more than two variables, mutual independence requires factorisation of every sub-collection, exactly as in Module 1. A useful sufficient condition in practice: if the joint density is a product of functions of each coordinate separately, the variables are independent.

::prop{title="Proposition 3.3.9 (Factorisation criterion for densities)"}
If $$f(x_1,\dots,x_n) = \prod_{i=1}^{n}h_i(x_i)$$ almost everywhere for non-negative functions $$h_i$$, then the $$X_i$$ are independent, and each $$X_i$$ has density proportional to $$h_i$$.
::end

::proof{title="Proof"}
The normalisation constant is the product of the constants $$c_i = \int h_i$$, so $$f = \prod_i (h_i/c_i)$$ and each factor integrates to one. Integrating over all coordinates except the $$i$$-th gives $$f_{X_i} = h_i/c_i$$, whence $$f = \prod_i f_{X_i}$$. Independence follows from Theorem 3.3.2. $$\blacksquare$$
::end

::exercise{title="Exercise 3.3.1" level="1"}
$$f(x,y) = e^{-(x+y)}$$ on $$x,y>0$$. Are $$X$$ and $$Y$$ independent? Identify the marginals.
@@hint
The density is a product of a function of $$x$$ and a function of $$y$$.
@@answer
Yes: $$f = e^{-x}\cdot e^{-y}$$, so $$X,Y$$ are independent $$\Exp(1)$$ variables.
::end

::exercise{title="Exercise 3.3.2" level="2"}
$$X,Y$$ independent with $$X\sim\Poi(\lambda_1)$$, $$Y\sim\Poi(\lambda_2)$$. Find the joint pmf and $$\Prob(X=Y)$$.
@@hint
$$p(x,y) = e^{-(\lambda_1+\lambda_2)}\lambda_1^{x}\lambda_2^{y}/(x!y!)$$; sum over $$x=y=k$$.
@@answer
$$\Prob(X=Y) = e^{-(\lambda_1+\lambda_2)}\sum_{k\ge0}\frac{(\lambda_1\lambda_2)^{k}}{(k!)^{2}} = e^{-(\lambda_1+\lambda_2)}I_0(2\sqrt{\lambda_1\lambda_2})$$, where $$I_0$$ is the modified Bessel function of order zero.
::end

::exercise{title="Exercise 3.3.3" level="3"}
Let $$X,Y$$ be independent $$\Unif(0,1)$$. Show that $$X+Y$$ and $$X-Y$$ are uncorrelated but not independent.
@@hint
Compute $$\Cov(X+Y, X-Y) = \Var X - \Var Y$$; then examine the support of the joint law of the pair.
@@answer
$$\Cov(X+Y,X-Y) = \Var X + \Cov(X,-Y)+\Cov(Y,X)+\Cov(Y,-Y) = \Var X - \Var Y = 0$$ since both are $$1/12$$. But the joint density of $$(S,D) = (X+Y, X-Y)$$ is supported on the diamond $$|d| < \min(s, 2-s)$$, $$0<s<2$$, which is not a rectangle, so $$S$$ and $$D$$ cannot be independent.
::end

::ref{book="TB3" sec="Ch. 4, §4.2 (Independent Random Variables)"}
::ref{book="TB2" sec="Ch. 2, §1 (Independence) and Ch. 10 (Covariance analysis)"}
