---
title: Total Probability
order: 8
slug: total-probability
minutes: 45
kind: Theory
blurb: Averaging over a partition, the countable and continuous forms, mixtures, and its role in Bayes' theorem.
objectives: State and prove the law of total probability for finite and countable partitions. || Apply the law to reliability, mixtures and two-stage experiments. || Use the continuous form with a conditioning density. || Explain how Bayes' theorem is obtained from the law of total probability.
prereqs: Topic 1.6 (conditional probability); Topic 1.5 (countable additivity).
---

# Splitting a probability into cases

Most hard probability questions become easy once the sample space is split into cases and each case is handled separately. The law of total probability makes that move rigorous: it says the probability of an event is the weighted average of its conditional probabilities, the weights being the probabilities of the cases.

::def{title="Definition 1.8.1 (Partition)"}
Events $$B_1, B_2, \dots$$ form a **partition** of $$\Omega$$ if they are pairwise disjoint and their union is $$\Omega$$. If $$\Prob(B_i) > 0$$ for every $$i$$ the partition is called **proper** for conditioning.
::end

::thm{title="Theorem 1.8.2 (Law of total probability)"}
Let $$B_1, B_2, \dots$$ be a countable partition of $$\Omega$$ with $$\Prob(B_i)>0$$ for all $$i$$. Then for every event $$A$$,
$$
\Prob(A) = \sum_{i \ge 1}\Prob(A \given B_i)\,\Prob(B_i).
$$
::end

::proof{title="Proof"}
The sets $$A \cap B_i$$ are pairwise disjoint because the $$B_i$$ are, and their union is
$$
\bigcup_{i\ge1}(A\cap B_i) = A \cap \Big(\bigcup_{i\ge1}B_i\Big) = A \cap \Omega = A.
$$
Countable additivity therefore gives $$\Prob(A) = \sum_i \Prob(A\cap B_i)$$, and the multiplication rule gives $$\Prob(A\cap B_i) = \Prob(A\given B_i)\Prob(B_i)$$. Substituting yields the claim. $$\blacksquare$$
::end

Two hypotheses are doing work and both are easy to forget. *Disjointness* is what licenses adding the probabilities; a cover that overlaps double-counts. *Countability* is what licenses the infinite sum; an uncountable partition would need an integral, which is the continuous form below.

::remark{title="Bayes' theorem is the same identity read backwards"}
The denominator in Bayes' theorem (Topic 1.7) is precisely the right-hand side of Theorem 1.8.2 applied to $$A$$. Written out, Bayes' theorem is
$$
\Prob(B_i\given A) = \frac{\Prob(A\given B_i)\Prob(B_i)}{\sum_j \Prob(A\given B_j)\Prob(B_j)},
$$
so the two results are a single computation viewed from opposite ends: total probability gives the marginal, Bayes redistributes it among the cases.
::end

# Finite partitions: worked cases

::ex{level="1" title="Example 1.8.3 (Two production lines)"}
A factory has two lines. Line 1 makes $$60\%$$ of the output with a $$2\%$$ defect rate; line 2 makes $$40\%$$ with a $$5\%$$ defect rate. Then
$$
\Prob(\text{defective}) = 0.02 \times 0.6 + 0.05 \times 0.4 = 0.012 + 0.020 = 0.032.
$$
Given a defective item, Bayes gives $$\Prob(\text{line 2}\given \text{defective}) = 0.020/0.032 = 0.625$$: the smaller line produces the majority of defects.
::end

::ex{level="2" title="Example 1.8.4 (Reliability of a parallel system)"}
A system works if at least one of $$n$$ independent components works, component $$i$$ failing with probability $$q_i$$. The complement route is shorter: the system fails iff every component fails, so
$$
\Prob(\text{failure}) = \prod_{i=1}^{n}q_i,\qquad \Prob(\text{works}) = 1 - \prod_{i=1}^{n}q_i.
$$
For $$n=3$$ with $$q_i = 0.1$$: $$\Prob(\text{works}) = 1 - 0.001 = 0.999$$. Using total probability over the status of the first component gives the same answer by a longer route — worth doing once to see that the two methods agree:
$$\Prob(\text{works}) = \Prob(\text{works}\given C_1 \text{ works})\Prob(C_1\text{ works}) + \Prob(\text{works}\given C_1\text{ fails})\Prob(C_1\text{ fails}) = 1\cdot 0.9 + (1-0.01)\cdot 0.1 = 0.9 + 0.099 = 0.999.$$
::end

::ex{level="2" title="Example 1.8.5 (Mixtures: a two-stage experiment)"}
An urn is chosen at random from three urns holding respectively 1, 2 and 3 red balls among 5 balls each. A ball is drawn from the chosen urn. Then
$$
\Prob(\text{red}) = \frac13\Big(\frac15 + \frac25 + \frac35\Big) = \frac13\cdot\frac{6}{5} = \frac{2}{5}.
$$
The distribution of "red" is a **mixture**: with probability $$1/3$$ each, the conditional probability is $$1/5, 2/5, 3/5$$. Mixtures are the general form of this computation, and their moments are weighted averages of the component moments — the fact behind the law of total expectation in Topic 4.1.
::end

# Countable partitions

::ex{level="3" title="Example 1.8.6 (Geometric tail via total probability)"}
Let $$N$$ be the number of tosses of a fair coin until the first head. For $$n \ge 1$$, condition on the first toss:
$$
\Prob(N = n) = \Prob(N = n \given H)\Prob(H) + \Prob(N = n\given T)\Prob(T) = 0 + \Prob(N = n-1)\cdot\tfrac12,
$$
for $$n \ge 2$$, with $$\Prob(N=1) = 1/2$$. Iterating gives $$\Prob(N = n) = 2^{-n}$$, the geometric law. This recursion — condition on the first step, obtain a relation, solve it — is the standard technique for first-passage problems and reappears for Markov chains in Module 5.
::end

# The continuous form

When the conditioning variable is continuous, the sum becomes an integral.

::thm{title="Theorem 1.8.7 (Total probability with a density) — supplementary"}
Let $$X$$ have density $$f_X$$ and let $$A$$ be an event whose conditional probability given $$X = x$$ is $$g(x) = \Prob(A \given X = x)$$. Then
$$
\Prob(A) = \int_{-\infty}^{\infty} g(x)\,f_X(x)\,\mathrm{d}x.
$$
::end

::proof{title="Proof sketch"}
The statement is a special case of Fubini's theorem applied to the joint measure of $$(X, \indicator{A})$$: integrating the conditional probability against the law of $$X$$ recovers the marginal probability of $$A$$. In the discrete approximation, split the range of $$X$$ into small intervals $$(x_j, x_j + \Delta]$$, apply Theorem 1.8.2, and let $$\Delta \to 0$$; the Riemann sums converge to the integral. A complete proof requires the general theory of conditional expectation (Topic 4.1) and the monotone convergence theorem. $$\blacksquare$$
::end

::ex{level="3" title="Example 1.8.8 (Beta-binomial: a mixture that produces a new family)"}
Let $$X \sim \Unif(0,1)$$ and, conditionally on $$X = x$$, let $$Y \sim \Bin(n, x)$$. Then for $$k = 0,\dots,n$$,
$$
\Prob(Y = k) = \int_0^1 \binom{n}{k}x^{k}(1-x)^{n-k}\,\mathrm{d}x = \binom{n}{k}\,\frac{k!\,(n-k)!}{(n+1)!} = \frac{1}{n+1},
$$
using the beta integral $$\int_0^1 x^{a}(1-x)^{b}\,\mathrm{d}x = a!\,b!/(a+b+1)!$$. So $$Y$$ is uniform on $$\{0,1,\dots,n\}$$. The mixture of binomials over a uniform mixing distribution is *not* binomial; the calculation shows exactly what it is. This is the discrete analogue of the fact that a mixture of normals with different means is not normal.
::end

::warn{title="Common pitfall"}
A partition must be fixed in advance and must not depend on the outcome of the experiment. Conditioning on "the urn that was chosen" is legitimate; conditioning on "the urn that produced a red ball" is not a partition of the same kind and gives a different (Bayesian) computation. Similarly, do not use a partition that overlaps: if $$B_1, B_2$$ overlap, $$\Prob(A\cap B_1) + \Prob(A\cap B_2)$$ double-counts $$A \cap B_1 \cap B_2$$.
::end

# Summary and key results

::key{title="Key results of this topic"}
- For a countable partition $$\{B_i\}$$: $$\Prob(A) = \sum_i \Prob(A\given B_i)\Prob(B_i)$$.
- The partition must be disjoint, exhaustive and fixed independently of $$A$$.
- Continuous version: $$\Prob(A) = \int \Prob(A\given X=x) f_X(x)\,\mathrm{d}x$$.
- Bayes' theorem is total probability in the denominator plus the definition of conditional probability in the numerator.
- Recursions obtained by conditioning on the first step solve first-passage and geometric-type problems.
::end

::exercise{title="Exercise 1.8.1" level="1"}
Three machines produce $$50\%, 30\%, 20\%$$ of a day's output with defect rates $$1\%, 2\%, 4\%$$. Find the overall defect rate and the probability that a defective item came from the third machine.
@@hint
Weight the defect rates, then apply Bayes.
@@answer
$$\Prob(D) = 0.005 + 0.006 + 0.008 = 0.019$$. Third machine: $$0.008/0.019 \approx 0.421$$.
::end

::exercise{title="Exercise 1.8.2" level="2"}
Let $$N$$ be Poisson with mean $$\lambda$$ and let $$S = \sum_{i=1}^{N}X_i$$ where the $$X_i$$ are i.i.d. Bernoulli($$p$$), independent of $$N$$. Find $$\Prob(S = k)$$.
@@hint
Condition on $$N = n$$ and use the binomial law, then sum over $$n \ge k$$.
@@answer
$$\Prob(S=k) = \sum_{n\ge k}\binom{n}{k}p^k(1-p)^{n-k}e^{-\lambda}\frac{\lambda^n}{n!}$$. Since $$\binom{n}{k}/n! = 1/(k!(n-k)!)$$, the sum becomes $$\frac{e^{-\lambda}(\lambda p)^k}{k!}\sum_{m\ge0}\frac{(\lambda(1-p))^m}{m!} = e^{-\lambda p}\frac{(\lambda p)^k}{k!}$$, a Poisson law with mean $$\lambda p$$. This is *Poisson thinning*, derived again in Topic 5.9 by a different route.
::end

::exercise{title="Exercise 1.8.3" level="3"}
A signal $$X$$ is either $$0$$ or $$1$$ with equal probability. It passes through a channel that flips it with probability $$\varepsilon$$, independently for each of two successive transmissions. Find the probability that the received value equals the transmitted one after two hops, and comment on the limit $$\varepsilon \to 1/2$$.
@@hint
Condition on the parity of the number of flips.
@@answer
The value is correct iff the number of flips is even: $$\Prob = (1-\varepsilon)^2 + \varepsilon^2 = 1 - 2\varepsilon + 2\varepsilon^2$$. At $$\varepsilon = 1/2$$ this equals $$1/2$$ for all inputs, so the channel carries no information: the received bit is independent of the transmitted one. At $$\varepsilon = 1$$ it equals 1 (two flips restore the bit), which is why a binary symmetric channel with $$\varepsilon > 1/2$$ is equivalent to one with $$1-\varepsilon$$.
::end

::ref{book="TB2" sec="Ch. 2, §2.3 (The law of total probability) and §2.4 (Random walk and ruin probability)"}
::ref{book="TB3" sec="Ch. 1, §1.4 (Conditional Probability and Bayes Theorem)"}
