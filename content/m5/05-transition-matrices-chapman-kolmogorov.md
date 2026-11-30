---
title: Transition Matrices and the Chapman–Kolmogorov Equations
order: 5
slug: transition-matrices
minutes: 55
kind: Theory
blurb: Stochastic matrices, n-step transitions as matrix powers, the Chapman–Kolmogorov equations and their consequences.
objectives: Write a transition matrix and verify that it is stochastic. || Prove that n-step transition probabilities are the entries of $P^n$. || Derive and use the Chapman–Kolmogorov equations. || Compute $n$-step probabilities for two-state and diagonalisable chains.
prereqs: Topic 5.4; matrix multiplication, eigenvalues.
---

# The transition matrix

For a finite state space $$S = \{1,\dots,m\}$$, the one-step transition probabilities form a matrix $$P = (p_{ij})$$ with two properties: all entries are non-negative, and every row sums to one. Such a matrix is called **stochastic**, and the whole theory of finite Markov chains is the theory of stochastic matrices.

::def{title="Definition 5.5.1 (Transition matrix)"}
$$P = (p_{ij})_{i,j\in S}$$ is the **transition matrix** of a time-homogeneous chain if $$p_{ij} = \Prob(X_{n+1}=j\given X_n=i)$$. It satisfies $$p_{ij}\ge0$$ and $$\sum_j p_{ij} = 1$$ for every $$i$$. If $$\mu$$ is the row vector of the initial distribution, the distribution of $$X_n$$ is $$\mu P^{n}$$.
::end

::thm{title="Theorem 5.5.2 (n-step transitions are matrix powers)"}
Let $$p_{ij}^{(n)} = \Prob(X_n = j \given X_0 = i)$$. Then $$p_{ij}^{(n)} = (P^{n})_{ij}$$.
::end

::proof{title="Proof (by induction)"}
For $$n=1$$ it is the definition. Suppose it holds for $$n$$. Condition on $$X_n$$:
$$
p_{ij}^{(n+1)} = \sum_{k}\Prob(X_n = k\given X_0=i)\Prob(X_{n+1}=j\given X_n=k) = \sum_k (P^{n})_{ik}\,p_{kj} = (P^{n+1})_{ij},
$$
using the Markov property to drop the conditioning on $$X_0$$ in the second factor. $$\blacksquare$$
::end

::thm{title="Theorem 5.5.3 (Chapman–Kolmogorov equations)"}
For $$m,n\ge0$$,
$$
p_{ij}^{(m+n)} = \sum_{k\in S}p_{ik}^{(m)}\,p_{kj}^{(n)},
$$
i.e. $$P^{m+n} = P^{m}P^{n}$$.
::end

::proof{title="Proof"}
Condition on the state at time $$m$$ and use the Markov property:
$$
\Prob(X_{m+n}=j\given X_0=i) = \sum_k\Prob(X_m = k\given X_0=i)\Prob(X_{m+n}=j\given X_m=k) = \sum_k p_{ik}^{(m)}p_{kj}^{(n)} .
$$
The second factor equals $$p_{kj}^{(n)}$$ by time-homogeneity. $$\blacksquare$$
::end

The equations are the matrix statement of "split the journey at an intermediate time and sum over the intermediate state". They are what makes the semigroup structure of the chain explicit, and their continuous-time analogue is the Kolmogorov forward and backward equations.

::ex{level="2" title="Example 5.5.4 (Two-state chain, computed in closed form)"}
Let $$P = \begin{pmatrix}1-a & a\\ b & 1-b\end{pmatrix}$$ with $$0<a,b<1$$. The eigenvalues are $$1$$ and $$\lambda = 1-a-b$$. Diagonalising,
$$
P^{n} = \frac{1}{a+b}\begin{pmatrix}b & a\\ b & a\end{pmatrix} + \frac{\lambda^{n}}{a+b}\begin{pmatrix}a & -a\\ -b & b\end{pmatrix}.
$$
Hence
$$
p_{11}^{(n)} = \frac{b}{a+b} + \frac{a}{a+b}(1-a-b)^{n} \longrightarrow \frac{b}{a+b}.
$$
The limit exists because $$|\lambda|<1$$, and it does not depend on the starting state — the chain forgets its initial condition geometrically, at rate $$|\lambda|$$.
::end

::ex{level="2" title="Example 5.5.5 (A three-state chain)"}
Let
$$
P = \begin{pmatrix}0.5&0.5&0\\0.25&0.5&0.25\\0&0.5&0.5\end{pmatrix}.
$$
Then
$$
P^{2} = \begin{pmatrix}0.375&0.5&0.125\\0.25&0.5&0.25\\0.125&0.5&0.375\end{pmatrix},
$$
so starting from state 1 the probability of being in state 3 after two steps is $$0.125$$. Note the symmetry: states 1 and 3 are interchangeable, and $$P^{2}$$ reflects that. This chain has period 2, which is why $$P^{2}$$ has a different pattern from $$P$$ — Topic 5.6 explains the alternation.
::end

::thm{title="Theorem 5.5.6 (Consequences of the semigroup property)"}
For a finite chain:

1. $$P^{n}$$ is stochastic for every $$n$$;
2. the row sums of every power are one, so probability is conserved;
3. if $$\mu$$ is a distribution then $$\mu P^{n}$$ is a distribution;
4. $$P^{n}$$ need not converge, even when $$P$$ has a unique stationary distribution — periodicity can prevent convergence.
::end

::proof{title="Proof"}
(1)–(3) are immediate from the interpretation as probabilities. For (4), take the deterministic cycle $$P = \begin{pmatrix}0&1\\1&0\end{pmatrix}$$: $$P^{n}$$ alternates between $$P$$ and the identity, so it does not converge, although the stationary distribution $$(1/2,1/2)$$ is unique. $$\blacksquare$$
::end

::warn{title="Common pitfall"}
A matrix with rows summing to one is stochastic; one with *columns* summing to one is the transpose convention, used when distributions are column vectors. Mixing conventions transposes every result, and in particular reverses the roles of left and right eigenvectors — the standard source of sign and orientation errors in this material. This textbook uses row vectors for distributions, so stationary distributions are left eigenvectors of $$P$$ satisfying $$\pi P = \pi$$.
::end

::exercise{title="Exercise 5.5.1" level="1"}
Is $$\begin{pmatrix}0.4&0.6\\0.9&0.1\end{pmatrix}$$ stochastic? Find $$p_{12}^{(2)}$$.
@@hint
Row sums must be one; compute the $$(1,2)$$ entry of $$P^{2}$$.
@@answer
Yes: rows sum to $$1$$. $$p^{(2)}_{12} = 0.4\cdot0.6+0.6\cdot0.1 = 0.24+0.06 = 0.30$$.
::end

::exercise{title="Exercise 5.5.2" level="2"}
For $$P = \begin{pmatrix}0.9&0.1\\0.2&0.8\end{pmatrix}$$, compute $$P^{3}_{11}$$ directly and via the spectral formula.
@@hint
$$a = 0.1$$, $$b = 0.2$$, $$\lambda = 0.7$$.
@@answer
Spectral: $$\frac{0.2}{0.3}+\frac{0.1}{0.3}(0.7)^{3} = 0.6667+0.3333(0.343) = 0.6667+0.1143 = 0.7810$$. Direct multiplication of $$P^{2} = \begin{pmatrix}0.83&0.17\\0.34&0.66\end{pmatrix}$$ by $$P$$ gives the same value for the $$(1,1)$$ entry: $$0.83\cdot0.9+0.17\cdot0.2 = 0.747+0.034 = 0.781$$.
::end

::exercise{title="Exercise 5.5.3" level="3"}
Show that if $$P$$ is stochastic then every eigenvalue satisfies $$|\lambda|\le1$$, and that $$\lambda = 1$$ is always an eigenvalue with left eigenvector the all-ones vector.
@@hint
Use the row-sum property and the maximum-row-sum bound on the spectral radius.
@@answer
Let $$\mathbf{1}$$ be the all-ones column vector. Then $$P\mathbf{1} = \mathbf{1}$$, so $$\mathbf{1}$$ is a right eigenvector with eigenvalue $$1$$. For the bound, for any eigenvalue $$\lambda$$ with eigenvector $$v$$, pick $$i$$ with $$|v_i|$$ maximal; then
$$|\lambda||v_i| = |\sum_j p_{ij}v_j|\le\sum_j p_{ij}|v_j|\le|v_i|\sum_j p_{ij} = |v_i|$$,
so $$|\lambda|\le1$$. (The all-ones *row* vector is the left eigenvector: $$\mathbf{1}^{\top}P = \mathbf{1}^{\top}$$.)
::end

::ref{book="TB1" sec="Ch. 1, §1.3–§1.4 (The transition probability matrix; n-step transition probabilities)"}
::ref{book="TB2" sec="Ch. 5, §2 (The Chapman–Kolmogorov equations)"}
