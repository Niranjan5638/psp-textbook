---
title: Non-Homogeneous Poisson Processes
order: 10
slug: nonhomogeneous-poisson
minutes: 55
kind: Theory
blurb: Time-varying intensity, the cumulative intensity, thinning, simulation by inversion, and applications.
objectives: Define the non-homogeneous Poisson process and its cumulative intensity. || Compute probabilities using the Poisson law with mean $\Lambda(t)$. || Use thinning to simulate or analyse a time-varying rate. || Transform a non-homogeneous process into a homogeneous one by a time change.
prereqs: Topic 5.8–5.9.
---

# When the rate changes

Real arrival rates are rarely constant: calls peak in the morning, failures cluster after installation, traffic follows a daily cycle. The non-homogeneous Poisson process keeps independence and the Poisson counts but allows the rate to vary with time.

::def{title="Definition 5.10.1 (Non-homogeneous Poisson process)"}
A counting process $$\{N_t\}$$ with $$N_0=0$$ is a **non-homogeneous Poisson process** with intensity function $$\lambda(t)\ge0$$ if

1. it has independent increments;
2. for $$s<t$$,
$$
N_t - N_s \sim \Poi\big(\Lambda(t) - \Lambda(s)\big),\qquad \Lambda(t) = \int_0^{t}\lambda(u)\,\mathrm{d}u .
$$
::end

$$\Lambda$$ is the **cumulative intensity** (or mean function). It is non-decreasing, and it plays the role that $$\lambda t$$ plays in the homogeneous case: the expected count in $$[s,t]$$ is $$\Lambda(t)-\Lambda(s)$$.

::prop{title="Proposition 5.10.2 (Infinitesimal characterisation)"}
Under Definition 5.10.1, as $$h\downarrow0$$,
$$
\Prob(N_{t+h}-N_t = 1) = \lambda(t)h + o(h),\qquad \Prob(N_{t+h}-N_t\ge2) = o(h).
$$
::end

::proof{title="Proof"}
$$\Prob(N_{t+h}-N_t = 1) = e^{-(\Lambda(t+h)-\Lambda(t))}\big(\Lambda(t+h)-\Lambda(t)\big) = \lambda(t)h + o(h)$$ since $$\Lambda(t+h)-\Lambda(t) = \lambda(t)h+o(h)$$ when $$\lambda$$ is continuous at $$t$$; the probability of two or more events is $$O(h^{2})$$. $$\blacksquare$$
::end

::ex{level="2" title="Example 5.10.3 (A daily cycle)"}
Suppose calls arrive with intensity $$\lambda(t) = 10 + 6\sin(2\pi t/24)$$ per hour, with $$t$$ in hours from midnight. The daily expected count is
$$
\Lambda(24) = \int_0^{24}\Big(10 + 6\sin\frac{\pi t}{12}\Big)\mathrm{d}t = 240 + 6\Big[-\frac{12}{\pi}\cos\frac{\pi t}{12}\Big]_0^{24} = 240,
$$
since the sine integrates to zero over a full period. For the morning peak, between 08:00 and 12:00 ($$t=8$$ to $$12$$),
$$
\int_8^{12}\Big(10 + 6\sin\frac{\pi t}{12}\Big)\mathrm{d}t = 40 + \frac{72}{\pi}\Big[-\cos\frac{\pi t}{12}\Big]_{8}^{12}
= 40 + \frac{72}{\pi}\Big(1 - \frac12\Big) = 40 + \frac{36}{\pi} \approx 51.46 .
$$
So about 51 calls are expected in those four hours, against an hourly average of 10: the peak is at $$t = 6$$ (06:00), and its effect persists into the morning. A useful check is that the intensity lies in $$[4,16]$$, so the four-hour count must lie in $$[16,64]$$; the value $$51.46$$ is comfortably inside, and any computation outside that window signals an arithmetic slip.
::end

::remark{title="Checking an integral by hand"}
The bound in the example — the intensity lies between $$4$$ and $$16$$ per hour, so four hours must yield between $$16$$ and $$64$$ calls — is the cheapest error check available. Integrals of a bounded intensity are bounded by the endpoints times the length, and a sign error in a cosine term is otherwise easy to miss. The same device checks the cumulative intensity in any application: plot it, and compare with the crude bounds.
::end

::thm{title="Theorem 5.10.4 (Time change to a homogeneous process)"}
Let $$N$$ be a non-homogeneous Poisson process with cumulative intensity $$\Lambda$$, and assume $$\Lambda$$ is continuous and strictly increasing with $$\Lambda(\infty)=\infty$$. Then the time-changed process
$$
\tilde N_s = N_{\Lambda^{-1}(s)}
$$
is a homogeneous Poisson process with rate 1. Conversely, if $$\tilde N$$ is homogeneous rate 1 then $$N_t = \tilde N_{\Lambda(t)}$$ is non-homogeneous with cumulative intensity $$\Lambda$$.
::end

::proof{title="Proof"}
For $$s_1<s_2$$, put $$t_i = \Lambda^{-1}(s_i)$$. Then
$$
\tilde N_{s_2}-\tilde N_{s_1} = N_{t_2}-N_{t_1}\sim\Poi\big(\Lambda(t_2)-\Lambda(t_1)\big) = \Poi(s_2-s_1),
$$
and increments over disjoint $$s$$-intervals correspond to increments over disjoint $$t$$-intervals, hence are independent. A counting process with independent increments and $$\Poi(s_2-s_1)$$ counts is homogeneous Poisson with rate 1 by Definition 5.8.1. $$\blacksquare$$
::end

::ex{level="3" title="Example 5.10.5 (Simulation by inversion and by thinning)"}
*Inversion.* If $$\Lambda$$ is invertible, generate homogeneous rate-1 arrivals $$\tilde T_1<\tilde T_2<\cdots$$ and set $$T_n = \Lambda^{-1}(\tilde T_n)$$. This is exact but requires inverting $$\Lambda$$.

*Thinning.* Choose $$\bar\lambda\ge\sup_t\lambda(t)$$. Generate a homogeneous process with rate $$\bar\lambda$$ and accept an arrival at time $$t$$ with probability $$\lambda(t)/\bar\lambda$$, independently. The accepted process is non-homogeneous with intensity $$\lambda$$: conditional on the homogeneous count in a small interval being one, acceptance is Bernoulli with the local ratio, so the infinitesimal probability becomes $$\bar\lambda h\cdot\lambda(t)/\bar\lambda = \lambda(t)h$$, which is the characterisation of Proposition 5.10.2.

Thinning is the standard method when $$\Lambda$$ is hard to invert, and it is what the laboratory widget in this textbook implements.
::end

::thm{title="Theorem 5.10.6 (Conditional uniformity in the non-homogeneous case)"}
Given $$N_t = n$$, the arrival times are distributed as the order statistics of $$n$$ independent variables with density
$$
f(s) = \frac{\lambda(s)}{\Lambda(t)},\qquad 0<s<t .
$$
::end

::proof{title="Proof sketch"}
The joint density of the ordered arrival times and the event $$N_t=n$$ is $$\prod_i\lambda(s_i)\cdot e^{-\Lambda(t)}$$; dividing by $$\Prob(N_t=n) = e^{-\Lambda(t)}\Lambda(t)^{n}/n!$$ gives $$n!\prod_i \lambda(s_i)/\Lambda(t)$$, which is the ordered-sample density for the stated $$f$$. $$\blacksquare$$
::end

::ex{level="2" title="Example 5.10.7 (Using the conditional law)"}
If three failures occur in a day under the intensity of Example 5.10.3, the expected time of the first failure is the mean of the minimum of three draws from $$f(s)\propto\lambda(s)$$, which is not the uniform answer $$24/4$$. The density is highest near the peak of $$\lambda$$, so the first failure is expected earlier than under a uniform model. This is why non-homogeneous models matter: they change conditional predictions, not only the total counts.
::end

::warn{title="Common pitfall"}
A non-homogeneous Poisson process does **not** have stationary increments: the count in $$[s,t]$$ depends on where the interval sits, through $$\Lambda(t)-\Lambda(s)$$. Nor are the inter-arrival times identically distributed — they are independent but have distributions depending on the arrival time. And $$\lambda(t)$$ is a rate, not a probability: it may exceed one, and it has units of events per unit time.
::end

::exercise{title="Exercise 5.10.1" level="1"}
Intensity $$\lambda(t) = 2t$$ for $$t\in[0,3]$$. Find the distribution of $$N_3$$ and the expected count.
@@hint
$$\Lambda(3) = \int_0^3 2t\,\mathrm{d}t = 9$$.
@@answer
$$N_3\sim\Poi(9)$$, mean 9, variance 9.
::end

::exercise{title="Exercise 5.10.2" level="2"}
With $$\lambda(t) = 2t$$, find $$\Prob(N_2 = 0)$$ and the expected number in $$[1,2]$$.
@@hint
$$\Lambda(2) = 4$$, $$\Lambda(2)-\Lambda(1) = 3$$.
@@answer
$$\Prob(N_2=0) = e^{-4}\approx0.0183$$; expected count in $$[1,2]$$ is $$3$$.
::end

::exercise{title="Exercise 5.10.3" level="3"}
Show that thinning with a dominating constant $$\bar\lambda$$ produces exactly the non-homogeneous law, by computing the probability of zero events in $$[s,t]$$ for the thinned process.
@@hint
Split $$[s,t]$$ into $$m$$ small intervals; survival means no accepted arrival in any of them.
@@answer
Divide $$[s,t]$$ into $$m$$ intervals of length $$h = (t-s)/m$$. In each, the homogeneous process has an arrival with probability $$\bar\lambda h+o(h)$$, and acceptance has probability $$\lambda(u)/\bar\lambda$$ at the interval's left endpoint $$u$$, so the probability of no accepted arrival in that interval is $$1-\lambda(u)h+o(h)$$. Independence across intervals gives
$$
\Prob(\text{no accepted arrival in }[s,t]) = \prod_{i}\big(1-\lambda(u_i)h\big)+o(1) \to \exp\Big(-\int_s^{t}\lambda(u)\,\mathrm{d}u\Big),
$$
which is the non-homogeneous Poisson probability of zero events, $$\exp(-(\Lambda(t)-\Lambda(s)))$$. The same argument applied to counts gives the full Poisson law.
::end

::ref{book="TB2" sec="Ch. 13 (Counting and queueing processes: non-homogeneous Poisson processes)"}
::ref{book="TB1" sec="Ch. 3 (Pure jump processes: time-dependent rates)"}
