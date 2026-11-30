---
title: The Markov Property and Markov Chains
order: 4
slug: markov-property
minutes: 55
kind: Theory
blurb: The Markov property, discrete-time chains, first-step analysis and the classical examples.
objectives: State the Markov property precisely and test it in examples. || Model a situation as a Markov chain by choosing the state space correctly. || Use first-step analysis to derive equations for probabilities and expectations. || Recognise the random walk, branching process and Ehrenfest chain.
prereqs: Modules 1–3; Topic 5.1.
---

# Memorylessness in time

The Markov property says that, given the present, the future is independent of the past. It is the temporal analogue of the memoryless property of the exponential distribution, and it is what makes long-run analysis tractable: the state at one time is a sufficient summary of everything that has happened.

::def{title="Definition 5.4.1 (Markov property)"}
A discrete-time process $$\{X_n\}$$ with countable state space $$S$$ is a **Markov chain** if for every $$n$$ and every states $$i_0,\dots,i_{n-1},i,j$$,
$$
\Prob(X_{n+1} = j \given X_n = i, X_{n-1}=i_{n-1},\dots,X_0=i_0) = \Prob(X_{n+1}=j \given X_n = i).
$$
If the right-hand side does not depend on $$n$$ the chain is **time-homogeneous**, and the numbers
$$
p_{ij} = \Prob(X_{n+1}=j\given X_n = i)
$$
are the **one-step transition probabilities**.
::end

The property is a statement about conditional probabilities, so it is a modelling assumption to be justified, not a fact to be discovered. The craft is in the state space: a process may fail to be Markov in one description and be Markov in a richer one.

::ex{level="2" title="Example 5.4.2 (A process that is not Markov, and its Markov enlargement)"}
Let $$X_n$$ be the number of heads in the first $$n$$ tosses of a fair coin. Then $$X_n$$ alone is not Markov: knowing $$X_n = k$$ does not determine the probability of $$X_{n+1} = k+1$$ unless you also know whether the last toss was a head — but that is determined by $$X_n - X_{n-1}$$, which the state does not record. Enlarging the state to $$(X_n, X_{n-1})$$, or simply to the sequence of tosses, restores the Markov property. The lesson: if the Markov property fails, the state is usually too coarse.
::end

::ex{level="1" title="Example 5.4.3 (Simple random walk)"}
Let $$S_0 = 0$$ and $$S_n = \sum_{k=1}^{n}\xi_k$$ with $$\xi_k$$ i.i.d. taking values $$+1$$ and $$-1$$ with probabilities $$p$$ and $$q = 1-p$$. Then
$$
\Prob(S_{n+1}=j\given S_n = i) = \begin{cases}p, & j = i+1,\\ q, & j = i-1,\\ 0, & \text{otherwise,}\end{cases}
$$
independent of the earlier history, because the increment $$\xi_{n+1}$$ is independent of $$\xi_1,\dots,\xi_n$$. So the walk is a Markov chain on $$\mathbb{Z}$$ with the transition probabilities above.
::end

::ex{level="2" title="Example 5.4.4 (Weather model and the Ehrenfest chain)"}
*Weather.* If tomorrow is dry with probability $$0.8$$ after a dry day and $$0.3$$ after a wet day, the chain on $$\{\text{dry},\text{wet}\}$$ has transition matrix $$\begin{pmatrix}0.8&0.2\\0.3&0.7\end{pmatrix}$$. It is Markov if the weather genuinely depends only on yesterday — an assumption to be checked against data, not assumed.

*Ehrenfest.* Two urns contain $$N$$ balls in total; at each step a ball is chosen uniformly and moved to the other urn. If $$X_n$$ is the number of balls in urn 1, then
$$
p_{i,i+1} = \frac{N-i}{N},\qquad p_{i,i-1} = \frac{i}{N}.
$$
This is Markov, and it models the approach to equilibrium of a gas. Note the drift is towards $$N/2$$: the chain is pulled back to the middle, which is why the stationary distribution is binomial rather than uniform.
::end

# First-step analysis

The standard computational device: condition on what happens in the first step, then use the Markov property to reset the problem.

::thm{title="Theorem 5.4.5 (First-step equations)"}
Let $$h(i) = \E[\text{reward until absorption} \given X_0 = i]$$ for a chain absorbed in a set $$A$$ with reward $$g(\cdot)$$. Then for $$i\notin A$$,
$$
h(i) = g(i) + \sum_{j}p_{ij}h(j),\qquad h(i) = g(i) \text{ for } i\in A .
$$
Similarly, for absorption probabilities $$u(i) = \Prob(\text{absorbed in } A \given X_0=i)$$,
$$
u(i) = \sum_j p_{ij}u(j),\qquad u(i) = 1 \text{ for } i\in A,\ u(i) = 0 \text{ for } i \text{ absorbing outside } A .
$$
::end

::proof{title="Proof"}
Condition on $$X_1$$. By the Markov property, given $$X_1 = j$$ the expected future reward is $$h(j)$$, and by the law of total expectation
$$
h(i) = \sum_j \Prob(X_1 = j\given X_0=i)\,\E[\text{reward}\given X_1 = j] = \sum_j p_{ij}\big(g(j) + h(j)\big)
$$
when the reward $$g(j)$$ is collected at each visit; collecting $$g(i)$$ at the initial state gives the displayed form. The absorption-probability equations are the special case $$g \equiv 0$$ with boundary values. $$\blacksquare$$
::end

::ex{level="3" title="Example 5.4.6 (Gambler's ruin, solved)"}
A gambler starts with $$\$i$$, plays until reaching $$0$$ or $$N$$, and wins each round with probability $$p$$. Let $$u_i$$ be the probability of reaching $$N$$. Then $$u_0 = 0$$, $$u_N = 1$$ and for $$1\le i\le N-1$$,
$$
u_i = p\,u_{i+1} + q\,u_{i-1}.
$$
This linear recurrence has characteristic equation $$p\lambda^{2} - \lambda + q = 0$$ with roots $$1$$ and $$q/p$$. For $$p\ne q$$ the solution is $$u_i = \frac{1-(q/p)^{i}}{1-(q/p)^{N}}$$; for $$p=q=1/2$$ it is $$u_i = i/N$$. With $$N = 10$$, $$i = 5$$, $$p = 0.45$$: $$q/p = 1.2222$$, so
$$
u_5 = \frac{1 - 1.2222^{5}}{1-1.2222^{10}} = \frac{1-2.7037}{1-7.3100} = \frac{-1.7037}{-6.3100} \approx 0.270.
$$
A small disadvantage compounds badly over ten steps. $$\blacksquare$$
::end

::warn{title="Common pitfall"}
The Markov property is about the *state*, not the *variable name*. "The queue length at time $$n$$" is Markov only if the service-time distribution is memoryless; with general service times one must include the remaining service time in the state. Similarly, "the price" is Markov only under the efficient-market assumption. Choosing the state space is the modelling decision that makes or breaks the analysis.
::end

::exercise{title="Exercise 5.4.1" level="1"}
Write the transition matrix for the random walk of Example 5.4.3 restricted to states $$\{0,1,2\}$$ with absorbing boundaries.
@@hint
Rows sum to one; boundaries are absorbing.
@@answer
$$\begin{pmatrix}1&0&0\\q&0&p\\0&0&1\end{pmatrix}$$. Note $$p_{11} = 0$$: the walk cannot stay put.
::end

::exercise{title="Exercise 5.4.2" level="2"}
In the weather model of Example 5.4.4, find the probability that it is dry two days from now given that it is dry today.
@@hint
Compute $$(P^{2})_{11}$$.
@@answer
$$P^{2}_{11} = 0.8\cdot0.8 + 0.2\cdot0.3 = 0.64+0.06 = 0.70$$.
::end

::exercise{title="Exercise 5.4.3" level="3"}
For the gambler's ruin with $$p = q = 1/2$$, find the expected duration of the game starting from $$i$$.
@@hint
Solve $$e_i = 1 + \frac12e_{i+1}+\frac12e_{i-1}$$ with $$e_0 = e_N = 0$$.
@@answer
The equation gives $$e_{i+1}-2e_i+e_{i-1} = -2$$, a linear recurrence whose solution with zero boundary values is $$e_i = i(N-i)$$. For $$N=10$$, $$i=5$$: $$e_5 = 25$$ rounds. The maximum duration is at the middle, as expected by symmetry.
::end

::ref{book="TB1" sec="Ch. 1, §1.1–§1.2 (Markov chains: definitions and examples)"}
::ref{book="TB2" sec="Ch. 5, §1 (Markov chains: definitions and transition matrices)"}
