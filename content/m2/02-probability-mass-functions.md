---
title: Probability Mass Functions
order: 2
slug: probability-mass-functions
minutes: 50
kind: Theory
blurb: The law of a discrete random variable, the standard discrete families, and how to compute with them.
objectives: Define the pmf of a discrete random variable and verify that a candidate function is a pmf. || Compute probabilities of events from a pmf. || Recognise Bernoulli, binomial, geometric, negative binomial and Poisson variables and state their parameters. || Derive the pmf of a transformed discrete variable.
prereqs: Topic 2.1; Module 1 counting and series.
---

# The law of a discrete variable

A discrete random variable takes its values in a finite or countable set. Its entire law is therefore a list of numbers — the probabilities of those values — and every question about it reduces to summing a subset of the list.

::def{title="Definition 2.2.1 (Probability mass function)"}
Let $$X$$ be a discrete random variable with range $$S = \{x_1, x_2, \dots\}$$. Its **probability mass function** (pmf) is
$$
p_X(x) = \Prob(X = x), \qquad x \in \mathbb{R},
$$
with $$p_X(x) = 0$$ for $$x \notin S$$. It satisfies
$$
p_X(x) \ge 0 \quad\text{for all } x, \qquad \sum_{x \in S}p_X(x) = 1,
$$
and for any set $$A$$, $$\Prob(X \in A) = \sum_{x \in A \cap S}p_X(x)$$.
::end

::proof{title="Why the two conditions hold"}
Non-negativity is axiom (P2). For the sum, the events $$\{X = x\}$$, $$x \in S$$, are pairwise disjoint with union $$\Omega$$ (because $$X$$ takes values in $$S$$ almost surely), so countable additivity gives $$\sum_{x\in S}p_X(x) = \Prob(\Omega) = 1$$. The last display is the same additivity applied to $$\{X \in A\} = \bigcup_{x \in A\cap S}\{X = x\}$$. $$\blacksquare$$
::end

Conversely, any non-negative function on a countable set $$S$$ summing to one is the pmf of some random variable (Topic 1.3, Theorem 1.3.3). This is why distributions can be specified by a formula alone.

::ex{level="1" title="Example 2.2.2 (Checking a candidate pmf)"}
For which $$c$$ is $$p(k) = c\,k$$ a pmf on $$\{1,2,3,4,5\}$$? We need $$\sum_{k=1}^{5}ck = 15c = 1$$, so $$c = 1/15$$. Then $$\Prob(X \ge 4) = (4+5)/15 = 3/5$$ and $$\Prob(X \text{ is even}) = (2+4)/15 = 2/5$$.
::end

# The standard discrete families

The five families below are developed in full, with derivations of their moments, in Topic 2.8. Here they are introduced with their pmfs and the mechanism that produces them, because the mechanism is what you must recognise in applications.

::def{title="Definition 2.2.3 (Bernoulli and binomial)"}
A **Bernoulli** variable $$X \sim \Bernoulli(p)$$, $$p \in [0,1]$$, takes values $$0,1$$ with
$$
\Prob(X = 1) = p,\qquad \Prob(X = 0) = 1-p.
$$
If $$X_1,\dots,X_n$$ are independent Bernoulli($$p$$), then $$X = \sum_{i=1}^{n}X_i$$ is **binomial** $$X \sim \Bin(n,p)$$ with
$$
\Prob(X = k) = \binom{n}{k}p^{k}(1-p)^{n-k},\qquad k = 0,1,\dots,n.
$$
::end

The binomial count arises from $$n$$ independent trials with constant success probability. Its pmf follows from Topic 1.6: each sequence with $$k$$ successes has probability $$p^k(1-p)^{n-k}$$, and there are $$\binom{n}{k}$$ such sequences.

::def{title="Definition 2.2.4 (Geometric and negative binomial)"}
For $$p \in (0,1]$$, the **geometric** variable counting trials up to and including the first success has
$$
\Prob(X = k) = (1-p)^{k-1}p, \qquad k = 1,2,\dots
$$
The **negative binomial** variable counting the trial on which the $$r$$-th success occurs, $$r \in \mathbb{N}$$, has
$$
\Prob(X = k) = \binom{k-1}{r-1}p^{r}(1-p)^{k-r},\qquad k = r, r+1, \dots
$$
::end

Two conventions for the geometric distribution are in use: the count of trials up to the first success (support $$\{1,2,\dots\}$$, as above) and the count of failures before it (support $$\{0,1,\dots\}$$, pmf $$(1-p)^k p$$). Both appear in the literature; this textbook uses the first and says so explicitly wherever it matters.

::def{title="Definition 2.2.5 (Poisson)"}
$$X$$ is **Poisson** with parameter $$\lambda > 0$$, written $$X \sim \Poi(\lambda)$$, if
$$
\Prob(X = k) = e^{-\lambda}\frac{\lambda^{k}}{k!},\qquad k = 0,1,2,\dots
$$
::end

::prop{title="Proposition 2.2.6 (Poisson pmf normalises)"}
$$\sum_{k \ge 0}e^{-\lambda}\lambda^{k}/k! = 1$$.
::end

::proof{title="Proof"}
Using the exponential series $$\sum_{k\ge0}\lambda^{k}/k! = e^{\lambda}$$, valid for every real $$\lambda$$, the sum equals $$e^{-\lambda}e^{\lambda} = 1$$. $$\blacksquare$$
::end

::ex{level="2" title="Example 2.2.7 (Binomial and Poisson probabilities)"}
If $$X \sim \Bin(10, 0.2)$$ then $$\Prob(X = 3) = \binom{10}{3}(0.2)^3(0.8)^7 = 120 \times 0.008 \times 0.2097152 \approx 0.2013$$. If $$Y \sim \Poi(2)$$ then $$\Prob(Y \ge 3) = 1 - e^{-2}(1 + 2 + 2) = 1 - 5e^{-2} \approx 0.3233$$.
::end

::ex{level="3" title="Example 2.2.8 (Poisson as a limit of binomial)"}
Let $$X_n \sim \Bin(n, \lambda/n)$$ with $$\lambda > 0$$ fixed. Then for each fixed $$k$$,
$$
\Prob(X_n = k) = \binom{n}{k}\Big(\frac{\lambda}{n}\Big)^{k}\Big(1-\frac{\lambda}{n}\Big)^{n-k} \longrightarrow e^{-\lambda}\frac{\lambda^{k}}{k!}.
$$
*Derivation.* Write the binomial coefficient as $$\frac{n(n-1)\cdots(n-k+1)}{k!}$$. Then
$$
\Prob(X_n = k) = \frac{\lambda^{k}}{k!}\cdot\frac{n(n-1)\cdots(n-k+1)}{n^{k}}\cdot\Big(1-\frac{\lambda}{n}\Big)^{n}\cdot\Big(1-\frac{\lambda}{n}\Big)^{-k}.
$$
As $$n\to\infty$$ the second factor tends to $$1$$ (a product of $$k$$ factors each tending to 1), the third tends to $$e^{-\lambda}$$ (the standard limit), and the fourth tends to $$1$$. The product converges to the Poisson pmf. This is the mathematical content of the "law of rare events": many trials, each with small probability, produce a Poisson count. The approximation is good when $$n \ge 20$$ and $$p \le 0.05$$; the error is bounded in Topic 4.10.
::end

# Computing with a pmf

::prop{title="Proposition 2.2.9 (Transformations of a discrete variable)"}
If $$X$$ is discrete with pmf $$p_X$$ and $$g : \mathbb{R}\to\mathbb{R}$$, then $$Y = g(X)$$ is discrete with
$$
p_Y(y) = \Prob(Y = y) = \sum_{x\,:\,g(x) = y}p_X(x).
$$
::end

::proof{title="Proof"}
$$\{Y = y\} = \{g(X) = y\} = \bigcup_{x \in g^{-1}(\{y\})}\{X = x\}$$, a countable disjoint union, so countable additivity gives the displayed sum. Distinct $$x$$ with the same image are *merged*, which is why a non-injective transformation reduces the number of values. $$\blacksquare$$
::end

::ex{level="2" title="Example 2.2.10 (A non-injective transformation)"}
Let $$X$$ be uniform on $$\{-2,-1,0,1,2\}$$ and $$Y = |X|$$. Then $$p_Y(0) = 1/5$$, while $$p_Y(1) = p_Y(2) = 2/5$$: the two values $$\pm 1$$ merge into $$1$$ and the two values $$\pm 2$$ into $$2$$. Failing to merge is the standard error in such problems.
::end

::warn{title="Common pitfall"}
A pmf is not a probability density: $$p_X(x)$$ may exceed one (for example $$p_X(0) = 0.9$$ is fine), whereas a density cannot exceed one on a set of positive length only in the sense that its integral over that set is at most one. The two objects are different, and confusing them leads to nonsense such as "the probability of a single point is $$f(x)$$".
::end

# Summary and key results

::key{title="Key results of this topic"}
- A pmf is non-negative, sums to one over the support, and gives $$\Prob(X\in A)$$ by summation.
- Bernoulli, binomial, geometric, negative binomial and Poisson are the standard discrete families; each has a mechanism (single trial, count of successes, waiting time, $$r$$-th success, rare events).
- Binomial with $$n\to\infty$$, $$p = \lambda/n\to0$$ converges to Poisson($$\lambda$$).
- For $$Y = g(X)$$, sum the pmf over the preimage of each value; merge equal images.
::end

::exercise{title="Exercise 2.2.1" level="1"}
$$X$$ has pmf $$p(k) = c(1/3)^{k}$$ for $$k = 0,1,2,\dots$$. Find $$c$$ and $$\Prob(X \ge 2)$$.
@@hint
Geometric series $$\sum_{k\ge0}r^k = 1/(1-r)$$.
@@answer
$$\sum_{k\ge0}(1/3)^k = 3/2$$, so $$c = 2/3$$. Then $$\Prob(X\ge2) = \frac23\sum_{k\ge2}3^{-k} = \frac23\cdot\frac{1/9}{2/3} = \frac19$$.
::end

::exercise{title="Exercise 2.2.2" level="2"}
Let $$X \sim \Bin(6, 0.4)$$. Compute $$\Prob(X \le 1)$$ and $$\Prob(X \text{ is odd})$$.
@@hint
$$\Prob(X\le1) = p(0)+p(1)$$; for the second sum $$k=1,3,5$$.
@@answer
$$p(0) = 0.6^6 = 0.046656$$, $$p(1) = 6(0.4)(0.6)^5 = 0.186624$$, so $$\Prob(X\le1) = 0.23328$$. Odd: $$p(1) = 0.186624$$, $$p(3) = 20(0.064)(0.216) = 0.27648$$, $$p(5) = 6(0.01024)(0.6) = 0.036864$$, total $$0.499968$$. (By symmetry of the binomial, odd and even counts are almost equally likely when $$n$$ is even and $$p = 0.4$$.)
::end

::exercise{title="Exercise 2.2.3" level="3"}
Let $$X \sim \Poi(\lambda)$$. Show that the mode of $$X$$ is $$\lfloor\lambda\rfloor$$ when $$\lambda$$ is not an integer, and that when $$\lambda$$ is an integer both $$\lambda-1$$ and $$\lambda$$ are modes.
@@hint
Examine the ratio $$p(k)/p(k-1)$$.
@@answer
$$\frac{p(k)}{p(k-1)} = \frac{e^{-\lambda}\lambda^k/k!}{e^{-\lambda}\lambda^{k-1}/(k-1)!} = \frac{\lambda}{k}$$. So $$p(k) > p(k-1)$$ iff $$k < \lambda$$, and $$p(k) < p(k-1)$$ iff $$k > \lambda$$. Hence the pmf increases up to $$k = \lfloor\lambda\rfloor$$ and decreases after; if $$\lambda$$ is an integer, $$\lambda/\lambda = 1$$ so $$p(\lambda) = p(\lambda-1)$$ and both are modes.
::end

::ref{book="TB3" sec="Ch. 2, §2.3 (Discrete and continuous random variables); Ch. 5, §5.1 (Some discrete distributions)"}
::ref{book="TB2" sec="Ch. 3, §4.1–§4.5 (Binomial, multinomial, geometric, negative binomial, Poisson)"}
