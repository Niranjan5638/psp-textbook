---
title: Combinatorial Methods in Probability
order: 4
slug: combinatorial-methods
minutes: 60
kind: Techniques
blurb: Counting principles, permutations, combinations, occupancy, inclusion-exclusion and the classical paradoxes.
objectives: Apply the multiplication principle, permutations and combinations to count outcomes. || Handle sampling with and without replacement, ordered and unordered. || Count via multinomial coefficients, stars and bars, and occupancy models. || Use inclusion-exclusion and compute derangements.
prereqs: Topic 1.3 (probability as a mass function on a discrete space).
---

# Why counting is still a technique

On a finite sample space with equally likely outcomes, probability reduces to counting:
$$
\Prob(A) = \frac{|A|}{|\Omega|}.
$$
Everything then depends on computing $$|A|$$ and $$|\Omega|$$ correctly. This topic collects the counting devices that recur throughout the course, and pairs each with a probability problem in which it is the natural tool. The emphasis is on *which* device applies: most errors in this material come from counting the right things in the wrong way, not from arithmetic.

::warn{title="The two rules that decide everything"}
Before counting, answer two questions. (1) Does order matter? (2) Is sampling with or without replacement? The four combinations give four different counts, and confusing them is the single most common error in combinatorial probability.
::end

# The multiplication principle

::prop{title="Proposition 1.4.1 (Multiplication principle)"}
If a procedure consists of $$k$$ successive stages, the $$i$$-th of which can be completed in $$n_i$$ ways regardless of the earlier choices, then the whole procedure can be completed in $$n_1 n_2 \cdots n_k$$ ways.
::end

::proof{title="Proof"}
By induction on $$k$$. For $$k=1$$ it is trivial. Assume it for $$k-1$$: there are $$n_1\cdots n_{k-1}$$ ways to reach the start of stage $$k$$, and from each of these there are exactly $$n_k$$ completions, so $$n_1\cdots n_{k-1}n_k$$ in total. The assumption that $$n_k$$ does not depend on earlier choices is exactly what makes the product valid. $$\blacksquare$$
::end

The hypothesis "regardless of earlier choices" is essential. If the number of continuations depends on what happened earlier, multiply along each branch and add over branches — that is, draw a tree and sum the leaves.

# Permutations and combinations

::def{title="Definition 1.4.2 (Permutations and combinations)"}
For $$0 \le r \le n$$:

- the number of **ordered** selections of $$r$$ distinct objects from $$n$$ is the falling factorial $$(n)_r = n(n-1)\cdots(n-r+1)$$; for $$r=n$$ this is $$n!$$, the number of **permutations** of $$n$$ objects;
- the number of **unordered** selections of $$r$$ distinct objects from $$n$$ is the binomial coefficient
$$
\binom{n}{r} = \frac{(n)_r}{r!} = \frac{n!}{r!\,(n-r)!}.
$$
::end

The division by $$r!$$ in the second line is the formal content of "order does not matter": each unordered selection corresponds to exactly $$r!$$ ordered ones.

::thm{title="Theorem 1.4.3 (Binomial theorem and Vandermonde identity)"}
For integers $$n \ge 0$$ and real $$x, y$$,
$$
(x+y)^{n} = \sum_{r=0}^{n}\binom{n}{r}x^{r}y^{n-r},
\qquad\text{and}\qquad
\binom{m+n}{k} = \sum_{j=0}^{k}\binom{m}{j}\binom{n}{k-j}.
$$
::end

::proof{title="Proof of the second identity (combinatorial)"}
Count the $$k$$-element subsets of a set $$S$$ with $$|S| = m+n$$, split as $$S = M \cup N$$ with $$|M| = m$$, $$|N| = n$$. A $$k$$-subset contains exactly $$j$$ elements of $$M$$ and $$k-j$$ of $$N$$, for some $$j$$ with $$0 \le j \le k$$. For each fixed $$j$$ there are $$\binom{m}{j}\binom{n}{k-j}$$ such subsets, and the cases are disjoint, so summing over $$j$$ counts all of them. The left side counts the same objects. Hence the identity. (The first identity follows by expanding the product of $$n$$ factors $$(x+y)$$ and grouping terms by the number of $$x$$'s chosen.) $$\blacksquare$$
::end

::ex{level="2" title="Example 1.4.4 (A poker hand)"}
A hand of 5 cards from a 52-card deck: $$|\Omega| = \binom{52}{5} = 2{,}598{,}960$$. The number of hands containing exactly two aces is $$\binom{4}{2}\binom{48}{3} = 6 \times 17{,}296 = 103{,}776$$, so
$$
\Prob(\text{exactly two aces}) = \frac{103{,}776}{2{,}598{,}960} \approx 0.0399.
$$
The count is a product because the choice of the two aces is independent of the choice of the three other cards; it is a binomial coefficient rather than a permutation because a hand has no order.
::end

# Sampling schemes

The four standard schemes, with $$n$$ objects and $$r$$ draws:

| Order matters | Replacement | Count | Probability of $$r$$ distinct objects |
| --- | --- | --- | --- |
| Yes | Yes | $$n^{r}$$ | $$\dfrac{(n)_r}{n^{r}}$$ |
| Yes | No | $$(n)_r$$ | $$1$$ |
| No | Yes | $$\dbinom{n+r-1}{r}$$ | — |
| No | No | $$\dbinom{n}{r}$$ | $$1$$ |

The third row is the **stars and bars** count: the number of ways to distribute $$r$$ indistinguishable balls into $$n$$ distinguishable boxes is $$\binom{n+r-1}{r}$$, equivalently the number of solutions of $$x_1 + \cdots + x_n = r$$ in non-negative integers.

::proof{title="Derivation of the stars-and-bars count"}
Represent a distribution by a string of $$r$$ stars and $$n-1$$ bars: the stars before the first bar are the balls in box 1, between the first and second bar the balls in box 2, and so on. For example with $$n = 3$$, $$r = 4$$, the string $$\star\star|\star||\star$$ means $$(2,1,0,1)$$. The correspondence is a bijection between distributions and arrangements of $$r$$ identical stars and $$n-1$$ identical bars, of which there are $$\binom{r+n-1}{r}$$. $$\blacksquare$$
::end

::ex{level="2" title="Example 1.4.5 (The birthday problem)"}
With $$n$$ people and 365 equally likely, independent birthdays, the probability that all birthdays differ is
$$
\Prob(\text{all distinct}) = \frac{(365)_n}{365^{n}} = \prod_{j=0}^{n-1}\Big(1 - \frac{j}{365}\Big).
$$
For $$n = 23$$ this is $$0.4927$$, so $$\Prob(\text{a shared birthday}) = 0.5073$$: just over half. The complement is easier to compute because "all distinct" is a single structured event, whereas "some coincidence" is a union over $$\binom{n}{2}$$ pairs that overlap heavily. Using $$\log(1-x) \approx -x$$,
$$
\Prob(\text{all distinct}) \approx \exp\Big(-\frac{n(n-1)}{2\cdot 365}\Big),
$$
which is $$0.5$$ when $$n \approx 1 + \sqrt{2\cdot 365 \ln 2} \approx 23.0$$. The $$\sqrt{365}$$ scaling, not 365, is the reason the answer feels small.
::end

# Occupancy and the maximum

::ex{level="3" title="Example 1.4.6 (Occupancy: balls into boxes)"}
Throw $$r$$ distinguishable balls independently into $$n$$ distinguishable boxes, all $$n^{r}$$ assignments equally likely. The probability that a specified set of $$k$$ boxes is empty is $$((n-k)/n)^{r}$$, and by inclusion-exclusion the probability that **no** box is empty is
$$
\sum_{j=0}^{n}(-1)^{j}\binom{n}{j}\Big(1 - \frac{j}{n}\Big)^{r}.
$$
For $$n = 6$$, $$r = 10$$: the terms are $$1 - 6(5/6)^{10} + 15(4/6)^{10} - 20(3/6)^{10} + 15(2/6)^{10} - 6(1/6)^{10}$$, i.e.
$$1 - 0.9690 + 0.2601 - 0.0195 + 0.0003 - 0 \approx 0.2718.$$
So with ten balls in six boxes, every box is occupied about 27% of the time.
::end

# Inclusion-exclusion

::thm{title="Theorem 1.4.7 (Inclusion–exclusion)"}
For events $$A_1, \dots, A_n$$ in a probability space,
$$
\Prob\Big(\bigcup_{i=1}^{n}A_i\Big) = \sum_{i}\Prob(A_i) - \sum_{i<j}\Prob(A_i\cap A_j) + \sum_{i<j<k}\Prob(A_i\cap A_j\cap A_k) - \cdots + (-1)^{n-1}\Prob\Big(\bigcap_{i=1}^{n}A_i\Big).
$$
::end

::proof{title="Proof"}
Let $$\omega \in \bigcup_i A_i$$ and suppose $$\omega$$ lies in exactly $$m \ge 1$$ of the sets. Its contribution to the right-hand side is
$$
\binom{m}{1} - \binom{m}{2} + \binom{m}{3} - \cdots + (-1)^{m-1}\binom{m}{m} = 1 - (1-1)^{m} = 1,
$$
using the binomial theorem. If $$\omega$$ lies in no $$A_i$$ its contribution is zero. Hence the right side equals $$\Prob\big(\bigcup_i A_i\big)$$. $$\blacksquare$$
::end

::ex{level="3" title="Example 1.4.8 (Derangements: the matching problem)"}
$$n$$ letters are placed at random into $$n$$ addressed envelopes. The probability that no letter is correctly addressed is
$$
\Prob(\text{no match}) = \sum_{j=0}^{n}\frac{(-1)^{j}}{j!} \longrightarrow e^{-1} \approx 0.3679 \quad (n \to \infty).
$$
Let $$A_i$$ be the event that letter $$i$$ is correctly placed. Then $$\Prob(A_{i_1}\cap\cdots\cap A_{i_k}) = (n-k)!/n!$$, and there are $$\binom{n}{k}$$ such intersections, so inclusion-exclusion gives
$$
\Prob\Big(\bigcup_i A_i\Big) = \sum_{k=1}^{n}(-1)^{k-1}\binom{n}{k}\frac{(n-k)!}{n!} = \sum_{k=1}^{n}\frac{(-1)^{k-1}}{k!},
$$
whence $$\Prob(\text{no match}) = 1 - \sum_{k=1}^n (-1)^{k-1}/k! = \sum_{j=0}^{n}(-1)^j/j!$$. Remarkably the limit is not 0 or 1 but $$1/e$$, and convergence is extremely fast: already for $$n=4$$ the value is $$0.375$$.
::end

::warn{title="Common pitfall"}
Do not divide by the wrong total. If the problem says "two cards are drawn", decide whether the sample space is ordered (52·51 outcomes) or unordered ($$\binom{52}{2}$$). Both give the same answer *provided* the numerator is counted in the same convention. Mixing conventions — an unordered numerator over an ordered denominator — is the most frequent source of wrong answers in this material.
::end

# Summary and key results

::key{title="Key results of this topic"}
- Multiplication principle: multiply across independent stages, add across branches.
- Ordered without replacement: $$(n)_r$$; unordered: $$\binom{n}{r}$$; with replacement ordered: $$n^r$$; unordered with replacement: $$\binom{n+r-1}{r}$$.
- Inclusion–exclusion converts a union into alternating sums of intersections.
- Derangements converge to $$1/e$$; the birthday threshold scales as $$\sqrt{365}$$.
::end

::exercise{title="Exercise 1.4.1" level="1"}
How many distinct arrangements are there of the letters of STATISTICS? What is the probability that a random arrangement begins with S?
@@hint
Multinomial coefficient: 10 letters with S×3, T×3, I×2, A×1, C×1.
@@answer
$$\frac{10!}{3!\,3!\,2!} = 50{,}400$$. Arrangements beginning with S: $$\frac{9!}{2!\,3!\,2!} = 15{,}120$$, so the probability is $$15{,}120/50{,}400 = 0.3 = 3/10$$ — which also follows directly because 3 of the 10 letters are S.
::end

::exercise{title="Exercise 1.4.2" level="2"}
A committee of 4 is chosen at random from 6 men and 5 women. Find the probability that it contains exactly 2 women.
@@hint
Hypergeometric: choose women from women, men from men.
@@answer
$$|\Omega| = \binom{11}{4} = 330$$; favourable $$= \binom{5}{2}\binom{6}{2} = 10 \times 15 = 150$$; probability $$= 150/330 = 5/11 \approx 0.4545$$.
::end

::exercise{title="Exercise 1.4.3" level="3"}
Show that the number of ways to place $$r$$ indistinguishable balls into $$n$$ boxes with **at most one** ball per box is $$\binom{n}{r}$$, and that the number of ways with **no restriction** exceeds it by a factor that grows like $$(r/n)^{r}$$ when $$r \ll n$$ is false. Then compute both for $$n = 10$$, $$r = 4$$.
@@hint
The first is a subset choice; the second is stars and bars.
@@answer
At most one per box is a choice of $$r$$ boxes from $$n$$: $$\binom{n}{r}$$. Unrestricted is stars and bars: $$\binom{n+r-1}{r}$$. For $$n=10$$, $$r=4$$: $$210$$ and $$\binom{13}{4} = 715$$, a ratio of $$3.4$$. The ratio $$\binom{n+r-1}{r}/\binom{n}{r} = \prod_{j=0}^{r-1}\frac{n+j}{n-j}$$ grows quickly with $$r/n$$; for $$r$$ comparable to $$n$$ it is exponential in $$n$$.
::end

::ref{book="TB2" sec="Ch. 1, §3.1–§3.6 (Counting, samples, occupancy, matching)"}
::ref{book="TB3" sec="Ch. 1, §1.3 (Combinatorics: probability on finite sample spaces)"}
