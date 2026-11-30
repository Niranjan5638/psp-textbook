---
title: The Poisson Process: Definition and Properties
order: 8
slug: poisson-process
minutes: 60
kind: Theory
blurb: The counting process with independent stationary increments, its axioms, distribution, thinning and superposition.
objectives: State the defining properties of the Poisson process and prove the Poisson distribution of $N_t$. || Verify independent and stationary increments. || Prove the thinning and superposition theorems. || Compute probabilities for merged and split streams.
prereqs: Topics 5.1–5.2; Module 2 (Poisson and exponential laws); Topic 3.6.
---

# Random events in continuous time

The Poisson process is the standard model for events occurring randomly in continuous time: arrivals at a queue, emissions from a radioactive source, failures of a component, claims on an insurer. It is the continuous-time analogue of Bernoulli trials, and it is characterised by three properties that are easy to state and strong enough to determine everything.

::def{title="Definition 5.8.1 (Poisson process)"}
A **Poisson process** with rate $$\lambda>0$$ is a counting process $$\{N_t : t\ge0\}$$ — non-decreasing, integer-valued, right-continuous with $$N_0 = 0$$ — satisfying

1. **independent increments:** for $$0\le t_1<\cdots<t_n$$ the increments $$N_{t_2}-N_{t_1},\dots,N_{t_n}-N_{t_{n-1}}$$ are independent;
2. **stationary increments:** $$N_{t+s}-N_t$$ has the same law as $$N_s$$ for all $$t,s\ge0$$;
3. **Poisson counts:** $$N_t\sim\Poi(\lambda t)$$, i.e.
$$
\Prob(N_t = k) = e^{-\lambda t}\frac{(\lambda t)^{k}}{k!},\qquad k = 0,1,2,\dots
$$
::end

::thm{title="Theorem 5.8.2 (Equivalence with the infinitesimal characterisation)"}
A counting process with $$N_0=0$$ and independent stationary increments is Poisson with rate $$\lambda$$ if and only if, as $$h\downarrow0$$,
$$
\Prob(N_h = 1) = \lambda h + o(h),\qquad \Prob(N_h \ge 2) = o(h).
$$
::end

::proof{title="Proof sketch"}
*Necessity* is a Taylor expansion of $$e^{-\lambda h}$$: $$\Prob(N_h=1) = \lambda h e^{-\lambda h} = \lambda h + O(h^{2})$$ and $$\Prob(N_h\ge2) = O(h^{2})$$.

*Sufficiency.* Let $$p_k(t) = \Prob(N_t = k)$$. Splitting the interval $$[0,t+h]$$ at $$t$$ and using independent stationary increments,
$$
p_0(t+h) = p_0(t)p_0(h) = p_0(t)\big(1 - \lambda h + o(h)\big),
$$
so $$p_0'(t) = -\lambda p_0(t)$$ with $$p_0(0)=1$$, giving $$p_0(t) = e^{-\lambda t}$$. For $$k\ge1$$,
$$
p_k(t+h) = p_k(t)p_0(h) + p_{k-1}(t)p_1(h) + o(h),
$$
which gives $$p_k'(t) = -\lambda p_k(t) + \lambda p_{k-1}(t)$$. Solving these recursively with $$p_k(0)=0$$ yields $$p_k(t) = e^{-\lambda t}(\lambda t)^{k}/k!$$ by induction. $$\blacksquare$$
::end

::ex{level="2" title="Example 5.8.3 (Basic computations)"}
Calls arrive as a Poisson process with rate $$\lambda = 3$$ per minute. Then

- the probability of exactly 4 calls in a minute is $$e^{-3}3^{4}/4! = 81e^{-3}/24 \approx 0.1680$$;
- the probability of at least one call in 30 seconds is $$1 - e^{-1.5} \approx 0.7769$$;
- the expected number in 10 minutes is $$30$$, with standard deviation $$\sqrt{30}\approx5.48$$.

Note the variance equals the mean: this is the signature of the Poisson family, and a check on whether the model fits.
::end

::thm{title="Theorem 5.8.4 (Superposition)"}
If $$N^{(1)}$$ and $$N^{(2)}$$ are independent Poisson processes with rates $$\lambda_1,\lambda_2$$, then $$N_t = N^{(1)}_t + N^{(2)}_t$$ is a Poisson process with rate $$\lambda_1+\lambda_2$$.
::end

::proof{title="Proof"}
Independence and stationarity of increments are inherited by the sum. For the counts, the sum of independent Poisson variables is Poisson with the summed rate (Example 3.6.3), so $$N_t\sim\Poi((\lambda_1+\lambda_2)t)$$. Definition 5.8.1 then identifies the sum as a Poisson process with the summed rate. $$\blacksquare$$
::end

::thm{title="Theorem 5.8.5 (Thinning)"}
Let $$N$$ be a Poisson process with rate $$\lambda$$, and let each arrival be independently classified as type 1 with probability $$p$$ and type 2 with probability $$1-p$$. Then the type-1 and type-2 processes $$N^{(1)}$$ and $$N^{(2)}$$ are independent Poisson processes with rates $$\lambda p$$ and $$\lambda(1-p)$$.
::end

::proof{title="Proof"}
For a fixed $$t$$, conditional on $$N_t = n$$ the number of type-1 arrivals is $$\Bin(n,p)$$, so
$$
\Prob(N^{(1)}_t = k) = \sum_{n\ge k}e^{-\lambda t}\frac{(\lambda t)^{n}}{n!}\binom{n}{k}p^{k}(1-p)^{n-k} = e^{-\lambda pt}\frac{(\lambda pt)^{k}}{k!},
$$
by the same calculation as Example 1.8.8. Independence of the two processes follows because the joint law factorises:
$$
\Prob(N^{(1)}_t = k, N^{(2)}_t = m) = e^{-\lambda t}\frac{(\lambda t)^{k+m}}{(k+m)!}\binom{k+m}{k}p^{k}(1-p)^{m} = \Prob(N^{(1)}_t=k)\Prob(N^{(2)}_t=m),
$$
and the increment structure is inherited. $$\blacksquare$$
::end

::ex{level="3" title="Example 5.8.6 (Thinning applied)"}
Emails arrive as a Poisson process at 20 per hour; 30% are spam, independently. Then spam arrives as a Poisson process at 6 per hour and legitimate mail at 14 per hour, and the two streams are independent. The probability that the first 5 arrivals are all legitimate is $$0.7^{5} = 0.16807$$. Note the simplicity: because the classification is independent of the arrival times, the classification sequence is i.i.d. Bernoulli, and questions about the order of types reduce to coin tosses.
::end

::thm{title="Theorem 5.8.7 (Conditional uniformity of arrival times)"}
Given $$N_t = n$$, the $$n$$ arrival times in $$[0,t]$$, ordered, have the joint law of the order statistics of $$n$$ independent uniform variables on $$[0,t]$$.
::end

::proof{title="Proof sketch"}
For $$0<s_1<\cdots<s_n<t$$, the probability that the first $$n$$ arrivals occur in the small intervals $$(s_i, s_i+\mathrm{d}s_i)$$ and none elsewhere in $$[0,t]$$ is
$$
\prod_{i=1}^{n}\big(\lambda\,\mathrm{d}s_i\big)\cdot e^{-\lambda t} = \lambda^{n}e^{-\lambda t}\,\mathrm{d}s_1\cdots\mathrm{d}s_n .
$$
Dividing by $$\Prob(N_t=n) = e^{-\lambda t}(\lambda t)^{n}/n!$$ gives $$n!\,t^{-n}\mathrm{d}s_1\cdots\mathrm{d}s_n$$, which is exactly the density of the ordered uniform sample. $$\blacksquare$$
::end

::ex{level="2" title="Example 5.8.8 (Uniformity in use)"}
If 10 calls arrive in an hour, the expected number arriving in the first 15 minutes is $$10 \times \frac14 = 2.5$$, and the probability that none arrives in the first 15 minutes is $$(3/4)^{10} \approx 0.0563$$. Conditional on the total, the arrivals are a uniform sample — so the "Poisson" structure disappears and only the uniform structure remains.
::end

::warn{title="Common pitfall"}
The Poisson process is not "events equally likely to occur at any time" in the sense of a deterministic grid; it is memoryless in continuous time. Conflating it with a discretised Bernoulli process leads to the error of assuming at most one event per small interval without justification — the infinitesimal axiom $$\Prob(N_h\ge2)=o(h)$$ is what licenses that. Also, the rate $$\lambda$$ scales with time: the count in an interval of length $$L$$ has mean $$\lambda L$$, not $$\lambda$$.
::end

::exercise{title="Exercise 5.8.1" level="1"}
Arrivals are Poisson with rate 5 per hour. Find the probability of exactly 3 arrivals in 2 hours and of none in 20 minutes.
@@hint
$$\lambda L = 10$$ and $$5/3$$ respectively.
@@answer
$$e^{-10}10^{3}/3! = 1000e^{-10}/6 \approx 0.00757$$. None in 20 minutes: $$e^{-5/3} \approx 0.1889$$.
::end

::exercise{title="Exercise 5.8.2" level="2"}
Two independent Poisson streams with rates 3 and 5 merge. Find the probability that the first arrival comes from the first stream, and the probability that the first two arrivals both come from the second.
@@hint
The merged process has rate 8, and each arrival is type 1 with probability $$3/8$$.
@@answer
First from stream 1: $$3/8$$. First two from stream 2: $$(5/8)^{2} = 25/64 \approx 0.3906$$.
::end

::exercise{title="Exercise 5.8.3" level="3"}
Show that a Poisson process with rate $$\lambda$$ conditioned on $$N_t = n$$ has, for any interval $$(a,b)\subseteq[0,t]$$, a $$\Bin(n,(b-a)/t)$$ number of arrivals in that interval.
@@hint
Use Theorem 5.8.7: a sum of indicators of uniform variables.
@@answer
Given $$N_t=n$$, the arrival times are $$n$$ i.i.d. uniform points on $$[0,t]$$, so the number falling in $$(a,b)$$ is a sum of $$n$$ independent Bernoulli variables with success probability $$(b-a)/t$$, hence $$\Bin(n,(b-a)/t)$$. This is the "Poisson process is a uniform sample given the total" property, and it is the basis of many simulation algorithms.
::end

::ref{book="TB2" sec="Ch. 13 (Counting processes: the Poisson process, thinning and superposition)"}
::ref{book="TB1" sec="Ch. 3 (Markov pure jump processes: the Poisson process as a special case)"}
