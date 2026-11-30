---
title: Inter-arrival Times and the Poisson Counting Process
order: 9
slug: interarrival-times
minutes: 55
kind: Theory
blurb: Exponential waiting times, the renewal structure of the Poisson process, order statistics, and the memoryless property in action.
objectives: Derive the exponential law of inter-arrival times and prove the converse. || Compute waiting-time and order-statistic probabilities. || Relate the counting and interval viewpoints. || Use the memoryless property to simplify conditional calculations.
prereqs: Topics 5.8; Module 2 (exponential law).
---

# From counts to waiting times

The Poisson process can be described either by the number of events in intervals (the counting viewpoint) or by the times between events (the interval viewpoint). The two are equivalent, and the bridge is the exponential distribution.

::def{title="Definition 5.9.1 (Arrival and inter-arrival times)"}
For a Poisson process $$\{N_t\}$$, the **arrival times** are $$T_1<T_2<\cdots$$ defined by
$$
T_n = \inf\{t : N_t = n\},
$$
and the **inter-arrival times** are $$X_1 = T_1$$, $$X_n = T_n - T_{n-1}$$ for $$n\ge2$$.
::end

::thm{title="Theorem 5.9.2 (Inter-arrival times are i.i.d. exponential)"}
For a Poisson process with rate $$\lambda$$, the inter-arrival times $$X_1,X_2,\dots$$ are independent and identically distributed $$\Exp(\lambda)$$.
::end

::proof{title="Proof"}
$$\Prob(X_1 > t) = \Prob(N_t = 0) = e^{-\lambda t}$$, so $$X_1\sim\Exp(\lambda)$$. For $$X_2$$, condition on $$T_1 = s$$ and use the memoryless structure of independent stationary increments: on $$(s,\infty)$$ the process $$\{N_{s+u}-N_s\}$$ is again a Poisson process with rate $$\lambda$$, independent of the past, so
$$
\Prob(X_2 > t \given T_1 = s) = \Prob(N_{s+t}-N_s = 0) = e^{-\lambda t},
$$
independently of $$s$$. Hence $$X_2$$ is exponential, independent of $$X_1$$; induction gives the result for all $$n$$. $$\blacksquare$$
::end

::thm{title="Theorem 5.9.3 (Converse: exponential gaps give a Poisson process)"}
If $$X_1,X_2,\dots$$ are i.i.d. $$\Exp(\lambda)$$ and $$N_t = \max\{n : X_1+\cdots+X_n\le t\}$$, then $$\{N_t\}$$ is a Poisson process with rate $$\lambda$$.
::end

::proof{title="Proof sketch"}
Let $$S_n = X_1+\cdots+X_n\sim\Gam(n,\lambda)$$. Then
$$
\Prob(N_t = n) = \Prob(S_n\le t < S_{n+1}) = \Prob(S_n\le t) - \Prob(S_{n+1}\le t).
$$
For integer $$n$$ the gamma distribution function has the Erlang form (Definition 2.8.6), so
$$
\Prob(N_t = n) = \Big(1 - e^{-\lambda t}\sum_{j=0}^{n-1}\frac{(\lambda t)^{j}}{j!}\Big) - \Big(1-e^{-\lambda t}\sum_{j=0}^{n}\frac{(\lambda t)^{j}}{j!}\Big) = e^{-\lambda t}\frac{(\lambda t)^{n}}{n!}.
$$
The increments are independent and stationary by the memorylessness of the exponential gaps. $$\blacksquare$$
::end

::ex{level="2" title="Example 5.9.4 (Waiting-time computations)"}
With rate $$\lambda = 0.5$$ per minute:

- $$\E T_1 = 2$$ minutes, $$\Var T_1 = 4$$;
- $$T_4\sim\Gam(4,0.5)$$, so $$\E T_4 = 8$$ minutes;
- $$\Prob(T_1 > 3) = e^{-1.5}\approx0.2231$$;
- $$\Prob(T_4 \le 10) = 1 - e^{-5}\sum_{j=0}^{3}5^{j}/j! = 1 - e^{-5}(1+5+12.5+20.833)\approx 0.7350$$.

The waiting time to the $$n$$-th arrival is gamma, not exponential: sums of exponentials accumulate.
::end

::thm{title="Theorem 5.9.5 (Memoryless property, and the residual life)"}
For any $$s,t\ge0$$, $$\Prob(T_1 > s+t \given T_1 > s) = \Prob(T_1 > t)$$. Consequently, at any fixed time $$s$$, the residual waiting time until the next arrival is $$\Exp(\lambda)$$, independent of what happened before $$s$$.
::end

::proof{title="Proof"}
The first statement is Example 2.3.9. For the second, the increment structure on $$(s,\infty)$$ is that of a fresh Poisson process, so the waiting time from $$s$$ to the next arrival is $$T_1$$ of that process, with the exponential law. $$\blacksquare$$
::end

::remark{title="The inspection paradox"}
The residual life at a *fixed* time is exponential with mean $$1/\lambda$$, but the residual life at a *randomly chosen arrival time* is different: conditioning on an arrival biases the choice towards long gaps. If one samples a time uniformly from a long interval, the gap containing that time has a length-biased distribution with mean $$2/\lambda$$, so the expected residual is $$1/\lambda$$ while the expected total gap is $$2/\lambda$$. This is the inspection (or waiting-time) paradox, and it is why "average waiting time experienced by a customer" exceeds "average gap divided by two" in many real queues.
::end

::ex{level="3" title="Example 5.9.6 (Probability that the $n$-th arrival is in an interval)"}
For $$a<b$$,
$$
\Prob(a < T_n \le b) = \Prob(N_a \le n-1) - \Prob(N_b \le n-1) = e^{-\lambda a}\sum_{j=0}^{n-1}\frac{(\lambda a)^{j}}{j!} - e^{-\lambda b}\sum_{j=0}^{n-1}\frac{(\lambda b)^{j}}{j!}.
$$
With $$\lambda = 1$$, $$n = 3$$, $$a = 2$$, $$b = 4$$: the first sum is $$e^{-2}(1+2+2) = 5e^{-2}\approx0.6767$$ and the second $$e^{-4}(1+4+8) = 13e^{-4}\approx0.2381$$, so the probability is $$\approx0.4386$$. The identity used is $$\{T_n\le t\} = \{N_t\ge n\}$$, which is worth remembering: arrival-time events are counting events. $$\blacksquare$$
::end

::warn{title="Common pitfall"}
$$T_n$$ is not exponentially distributed for $$n\ge2$$; it is gamma. And the inter-arrival times are independent only because the increments are independent — for a non-homogeneous process they remain independent but are no longer identically distributed, and for a general renewal process they are i.i.d. but not exponential. Mixing these three cases is the standard error in this topic.
::end

::exercise{title="Exercise 5.9.1" level="1"}
Rate 2 per minute. Find $$\Prob(T_2 \le 1)$$ and $$\Prob(T_3 > 2)$$.
@@hint
$$T_n\sim\Gam(n,2)$$; use the Erlang form.
@@answer
$$\Prob(T_2\le1) = 1-e^{-2}(1+2) = 1-3e^{-2}\approx0.59399$$. $$\Prob(T_3>2) = e^{-4}\sum_{j=0}^{2}4^{j}/j! = 13e^{-4}\approx0.23810$$.
::end

::exercise{title="Exercise 5.9.2" level="2"}
Given that exactly one arrival occurred in $$[0,1]$$, find the probability it occurred before $$0.5$$, and the expected time of the arrival.
@@hint
Conditional on the count, the arrival time is uniform on $$[0,1]$$.
@@answer
Uniformity gives probability $$0.5$$ and expected time $$0.5$$. Note the result does not depend on $$\lambda$$ — a consequence of Theorem 5.8.7.
::end

::exercise{title="Exercise 5.9.3" level="3"}
Show that the sum of the first $$n$$ inter-arrival times has a gamma distribution, and use the CLT to approximate the time of the 100th arrival when $$\lambda = 1$$.
@@hint
$$T_n = \sum_{i\le n}X_i$$; apply the CLT to the exponential sum.
@@answer
$$T_n\sim\Gam(n,\lambda)$$ by Theorem 3.6.5. For $$n=100$$, $$\lambda=1$$: $$\E T_{100} = 100$$, $$\Var T_{100} = 100$$, so $$T_{100}\approx\normal(100,100)$$ and, for instance, $$\Prob(T_{100}\le 115)\approx\Phi(1.5) = 0.9332$$. The exact value is $$\Prob(T_{100}\le115) = \Prob(\text{Poi}(115)\ge100) \approx 0.9284$$, so the normal approximation ($$0.9332$$) is accurate to about $$0.005$$ — good, but not exact, and the discrepancy is entirely in the tail, where the gamma is right-skewed.
::end

::ref{book="TB2" sec="Ch. 13 (Counting processes: inter-arrival times and the exponential law)"}
::ref{book="TB1" sec="Ch. 3 (Markov pure jump processes: holding times and the Poisson process)"}
