---
title: Classification of States and Limiting Behaviour
order: 6
slug: classification-of-states
minutes: 60
kind: Theory
blurb: Communicating classes, irreducibility, transience and recurrence, positive and null recurrence, periodicity, absorption.
objectives: Compute communicating classes and decide irreducibility. || Apply the criteria for transience and recurrence. || Distinguish positive from null recurrence and compute expected return times. || Determine the period of a state and identify absorbing states.
prereqs: Topics 5.4–5.5.
---

# Which states are visited again?

Long-run behaviour of a chain depends on the structure of its state space. Two questions organise everything: can the chain get from $$i$$ to $$j$$, and if it returns to $$i$$, does it return infinitely often? The answers are properties of the *graph* of the chain, computed from which transition probabilities are positive.

::def{title="Definition 5.6.1 (Accessibility and communication)"}
State $$j$$ is **accessible** from $$i$$, written $$i\to j$$, if $$p_{ij}^{(n)}>0$$ for some $$n\ge0$$. States $$i$$ and $$j$$ **communicate**, written $$i\leftrightarrow j$$, if $$i\to j$$ and $$j\to i$$. Communication is an equivalence relation, and its classes are the **communicating classes**.
::end

::proof{title="Proof that communication is an equivalence relation"}
Reflexivity: $$p_{ii}^{(0)} = 1 > 0$$. Symmetry is by definition. Transitivity: if $$p_{ij}^{(m)}>0$$ and $$p_{jk}^{(n)}>0$$ then by Chapman–Kolmogorov $$p_{ik}^{(m+n)}\ge p_{ij}^{(m)}p_{jk}^{(n)}>0$$. Hence the classes partition the state space. $$\blacksquare$$
::end

::def{title="Definition 5.6.2 (Irreducibility, closed class, absorption)"}
A chain is **irreducible** if all states communicate, i.e. there is a single communicating class. A class $$C$$ is **closed** if no transition leaves it: $$p_{ij} = 0$$ for $$i\in C$$, $$j\notin C$$. A closed class consisting of one state $$i$$ with $$p_{ii}=1$$ is an **absorbing state**.
::end

::ex{level="1" title="Example 5.6.3 (Classes in a five-state chain)"}
Consider
$$
P = \begin{pmatrix}
1 & 0 & 0 & 0 & 0\\
0.2 & 0.3 & 0.5 & 0 & 0\\
0 & 0.4 & 0.6 & 0 & 0\\
0 & 0 & 0 & 0.5 & 0.5\\
0 & 0 & 0 & 0.9 & 0.1
\end{pmatrix}.
$$
State 1 is absorbing. States 2 and 3 communicate (each reaches the other) and form a closed class, since rows 2 and 3 have no mass outside $$\{2,3\}$$. States 4 and 5 communicate and form a closed class. There are three communicating classes; the chain is not irreducible, and once in a class it never leaves.
::end

# Recurrence and transience

::def{title="Definition 5.6.4 (Recurrent and transient states)"}
Let $$f_{ii}$$ be the probability, starting from $$i$$, of ever returning to $$i$$:
$$
f_{ii} = \Prob(X_n = i \text{ for some } n\ge1 \given X_0 = i).
$$
State $$i$$ is **recurrent** if $$f_{ii} = 1$$ and **transient** if $$f_{ii}<1$$.
::end

::thm{title="Theorem 5.6.5 (Recurrence criterion)"}
State $$i$$ is recurrent if and only if
$$
\sum_{n\ge0}p_{ii}^{(n)} = \infty,
$$
and transient if and only if the sum is finite. Moreover, if $$i$$ is recurrent then the number of visits to $$i$$ is infinite almost surely; if transient, it is finite almost surely.
::end

::proof{title="Proof"}
Let $$N_i = \sum_{n\ge0}\indicator{X_n = i}$$ be the number of visits. Each return to $$i$$ restarts the process by the Markov property, so the number of returns is geometric with success probability $$f_{ii}$$: $$\Prob(N_i = k) = f_{ii}^{k}(1-f_{ii})$$. Hence
$$
\E[N_i\given X_0=i] = \sum_{n\ge0}p_{ii}^{(n)} = \frac{1}{1-f_{ii}} ,
$$
which is infinite iff $$f_{ii} = 1$$. Since $$N_i$$ is integer-valued, infinite expectation forces infinite value with positive probability, and the geometric structure makes that probability one. $$\blacksquare$$
::end

::ex{level="2" title="Example 5.6.6 (Symmetric random walk on $\mathbb{Z}$ is recurrent)"}
For the symmetric walk, $$p_{00}^{(2n)} = \binom{2n}{n}2^{-2n}\sim \frac{1}{\sqrt{\pi n}}$$ by Stirling's formula. Hence $$\sum_n p_{00}^{(n)} = \sum_n p_{00}^{(2n)} \ge c\sum_n n^{-1/2} = \infty$$, so the walk returns to 0 with probability one. In fact the expected return time is infinite, which makes the walk *null recurrent*.
::end

::ex{level="2" title="Example 5.6.7 (Biased walk is transient)"}
For $$p\ne q$$, the walk has a drift, and one computes $$f_{00} = 1-|p-q|<1$$: there is a positive probability of never returning. Hence $$\sum_n p_{00}^{(n)}<\infty$$ and the state is transient. The same computation shows the walk diverges to $$+\infty$$ or $$-\infty$$ according to the sign of the drift.
::end

::thm{title="Theorem 5.6.8 (Positive versus null recurrence)"}
For a recurrent state $$i$$, let $$m_i = \E[\text{return time to } i \given X_0 = i]$$. Then $$i$$ is **positive recurrent** if $$m_i<\infty$$ and **null recurrent** if $$m_i = \infty$$. A finite irreducible chain is always positive recurrent.
::end

::proof{title="Proof of the finite case"}
Let $$m$$ be the number of states. For any $$i,j$$ irreducibility gives $$n_{ij}\le m-1$$ with $$p_{ij}^{(n_{ij})}>0$$; set $$\rho = \min_{i,j}p_{ij}^{(n_{ij})}>0$$ (a minimum over finitely many positive numbers). Then $$\Prob(\text{return to } i \text{ within } m \text{ steps}) \ge \rho$$ uniformly, so the return time is stochastically dominated by a geometric variable with parameter $$\rho$$, which has finite mean. Hence $$m_i<\infty$$. $$\blacksquare$$
::end

::def{title="Definition 5.6.9 (Period)"}
The **period** of state $$i$$ is $$d(i) = \gcd\{n\ge1 : p_{ii}^{(n)}>0\}$$. The state is **aperiodic** if $$d(i) = 1$$. States in the same communicating class share a period.
::end

::proof{title="Proof that period is a class property"}
If $$i\leftrightarrow j$$ with $$p_{ij}^{(m)}>0$$ and $$p_{ji}^{(k)}>0$$, then whenever $$p_{jj}^{(n)}>0$$ we have $$p_{ii}^{(m+n+k)}\ge p_{ij}^{(m)}p_{jj}^{(n)}p_{ji}^{(k)}>0$$, so $$d(i)$$ divides $$m+n+k$$ for every such $$n$$; and $$p_{ii}^{(m+k)}>0$$ gives $$d(i)\mid m+k$$. Hence $$d(i)$$ divides every $$n$$ with $$p_{jj}^{(n)}>0$$, so $$d(i)\mid d(j)$$; by symmetry $$d(j)\mid d(i)$$, and they are equal. $$\blacksquare$$
::end

::ex{level="2" title="Example 5.6.10 (Period 2)"}
For the simple random walk on $$\mathbb{Z}$$, $$p_{00}^{(n)}>0$$ only for even $$n$$, so the period is 2. The two-state chain $$P = \begin{pmatrix}0&1\\1&0\end{pmatrix}$$ also has period 2. A self-loop anywhere in an irreducible class makes the whole class aperiodic: if $$p_{ii}>0$$ then $$d(i) = 1$$, and by the proposition the class is aperiodic.
::end

::thm{title="Theorem 5.6.11 (Structure theorem)"}
Every recurrent class is closed, and every finite closed class is recurrent.
::end

::proof{title="Proof sketch"}
If a recurrent class $$C$$ were not closed, some $$i\in C$$ would reach $$j\notin C$$ with positive probability, and since $$j$$ cannot return to $$C$$, the probability of never returning to $$i$$ would be positive, contradicting recurrence. Conversely, if $$C$$ is finite and closed, then within $$C$$ some state must be visited infinitely often (finitely many states, infinitely many steps); that state is recurrent, and recurrence is a class property, so all of $$C$$ is recurrent. $$\blacksquare$$
::end

::warn{title="Common pitfall"}
Recurrence does not mean "returns soon". The symmetric random walk in one dimension is recurrent, but the expected return time is infinite, so it returns with probability one yet the mean waiting time diverges. Also, recurrence in $$\mathbb{Z}$$ does not survive in $$\mathbb{Z}^{2}$$ in the same way — the two-dimensional walk is still recurrent, but the three-dimensional one is transient (Pólya's theorem), which shows how delicate the criterion is.
::end

::exercise{title="Exercise 5.6.1" level="1"}
Classify the states of $$P = \begin{pmatrix}1&0\\0.5&0.5\end{pmatrix}$$.
@@hint
State 1 is absorbing; state 2 can reach 1 but not conversely.
@@answer
State 1 is absorbing and recurrent; state 2 is transient. The communicating classes are $$\{1\}$$ and $$\{2\}$$.
::end

::exercise{title="Exercise 5.6.2" level="2"}
Show that the Ehrenfest chain (Example 5.4.4) has period 2.
@@hint
The parity of the number of balls in urn 1 flips at every step.
@@answer
Each move changes $$X_n$$ by $$\pm1$$, so $$X_n$$ and $$X_0$$ have the same parity iff $$n$$ is even. Hence $$p_{ii}^{(n)} = 0$$ for odd $$n$$ and the period is 2.
::end

::exercise{title="Exercise 5.6.3" level="3"}
Prove that a finite irreducible chain with at least one self-loop is aperiodic, and give an example of a finite irreducible chain with no self-loop that is aperiodic.
@@hint
A self-loop gives $$d=1$$. For the second part, a period-3 cycle with one extra edge.
@@answer
If $$p_{ii}>0$$ then $$p_{ii}^{(1)}>0$$, so the set whose gcd is $$d(i)$$ contains 1, hence $$d(i)=1$$; by Proposition 5.6.9 the whole class is aperiodic. An example without self-loops: the three-state chain with $$p_{12}=p_{23}=p_{31}=1/2$$ and additionally $$p_{11}$$ absent but $$p_{12}=p_{13}=\ldots$$; concretely, take
$$P = \begin{pmatrix}0&1/2&1/2\\ 0&0&1\\ 1&0&0\end{pmatrix}$$,
whose cycle lengths are $$2$$ (1→2→3→1 has length 3; 1→3→1 has length 2) and $$3$$, so the gcd is 1 and the chain is aperiodic despite having no self-loop.
::end

::ref{book="TB1" sec="Ch. 1, §1.5 (The classification of states) and §1.6 (Absorption probabilities)"}
::ref{book="TB2" sec="Ch. 5, §5 (A classification of states and ergodicity)"}
