---
title: Conditional Probability and Independence
order: 6
slug: conditional-probability-and-independence
minutes: 55
kind: Theory
blurb: Conditioning on information, the multiplication rule, and the difference between pairwise and mutual independence.
objectives: Compute conditional probabilities from a model and interpret them correctly. || Apply the multiplication rule and tree diagrams to sequential experiments. || Test independence of events and of collections of events. || Distinguish pairwise from mutual independence and give a counterexample.
prereqs: Topics 1.3–1.5.
---

# Information changes probability

Probability answers questions of the form "how likely is $$A$$?". Conditional probability answers the sharper question "how likely is $$A$$, given that we already know $$B$$ has happened?". The definition is not a new axiom; it is the unique way of restricting a probability measure to the part of the sample space where $$B$$ holds, rescaled so that the restricted object is again a probability measure.

::def{title="Definition 1.6.1 (Conditional probability)"}
Let $$(\Omega,\mathcal{F},\Prob)$$ be a probability space and $$B \in \mathcal{F}$$ with $$\Prob(B) > 0$$. For $$A \in \mathcal{F}$$ the **conditional probability of $$A$$ given $$B$$** is
$$
\Prob(A \given B) = \frac{\Prob(A \cap B)}{\Prob(B)}.
$$
::end

::prop{title="Proposition 1.6.2 ($\Prob(\cdot \given B)$ is a probability measure)"}
For fixed $$B$$ with $$\Prob(B)>0$$, the map $$A \mapsto \Prob(A\given B)$$ is a probability measure on $$(\Omega,\mathcal{F})$$.
::end

::proof{title="Proof"}
Normalisation: $$\Prob(\Omega\given B) = \Prob(B)/\Prob(B) = 1$$. Non-negativity is inherited from $$\Prob$$. For pairwise disjoint $$A_1, A_2, \dots$$, the sets $$A_n \cap B$$ are pairwise disjoint with union $$\big(\bigcup_n A_n\big)\cap B$$, so
$$
\Prob\Big(\bigcup_n A_n \given B\Big) = \frac{\Prob\big(\bigcup_n (A_n\cap B)\big)}{\Prob(B)} = \frac{\sum_n \Prob(A_n\cap B)}{\Prob(B)} = \sum_n \Prob(A_n\given B). \qquad \blacksquare
$$
::end

Because conditioning on $$B$$ is itself a probability measure, *every* result proved for probability measures holds conditionally. That is why one may use inclusion–exclusion, continuity and monotonicity inside a conditional probability without further justification.

::ex{level="2" title="Example 1.6.3 (Conditioning on a sum: two dice)"}
Two fair dice are rolled. Let $$S$$ be the sum. Compute $$\Prob(\text{first die} = 4 \given S = 7)$$. The conditioning event has six outcomes $$(1,6),\dots,(6,1)$$, all equally likely, and exactly one has first die 4. Hence the conditional probability is $$1/6$$. By contrast
$$
\Prob(\text{first die} = 4 \given S = 8) = \frac{1}{5},
$$
since $$S = 8$$ has five outcomes and again one has first die 4. Conditioning on different information gives different answers, even though "first die is 4" is the same event: this is the whole content of the definition.
::end

# The multiplication rule and trees

Rearranging the definition gives the **multiplication rule**:
$$
\Prob(A \cap B) = \Prob(A\given B)\Prob(B) = \Prob(B\given A)\Prob(A),
$$
and by iteration, for events $$A_1,\dots,A_n$$ with the relevant conditional probabilities defined,
$$
\Prob(A_1\cap\cdots\cap A_n) = \Prob(A_1)\,\Prob(A_2\given A_1)\,\Prob(A_3\given A_1\cap A_2)\cdots\Prob(A_n\given A_1\cap\cdots\cap A_{n-1}).
$$

::proof{title="Proof of the iterated rule (by induction)"}
For $$n=2$$ it is the definition. Suppose it holds for $$n-1$$. Then with $$C = A_1\cap\cdots\cap A_{n-1}$$,
$$
\Prob(C\cap A_n) = \Prob(A_n\given C)\Prob(C),
$$
and substituting the inductive hypothesis for $$\Prob(C)$$ gives the formula for $$n$$. The hypothesis $$\Prob(C)>0$$ ensures each conditional probability is defined. $$\blacksquare$$
::end

The rule is the algebra behind **tree diagrams**: multiply along a path, add across paths. In an urn problem with drawing without replacement, the branch probabilities change after each draw precisely because they are conditional.

::ex{level="2" title="Example 1.6.4 (Drawing without replacement)"}
An urn has 5 red and 3 blue balls. Two are drawn without replacement. Then
$$
\Prob(\text{both red}) = \frac{5}{8}\cdot\frac{4}{7} = \frac{20}{56} = \frac{5}{14},
$$
and $$\Prob(\text{one of each}) = \frac58\cdot\frac37 + \frac38\cdot\frac57 = \frac{30}{56} = \frac{15}{28}$$. The two paths for "one of each" are disjoint, so their probabilities add; each path is a product of conditional probabilities.
::end

# Independence

::def{title="Definition 1.6.5 (Independence of two events)"}
Events $$A$$ and $$B$$ are **independent** if
$$
\Prob(A\cap B) = \Prob(A)\Prob(B).
$$
If in addition $$\Prob(B)>0$$, this is equivalent to $$\Prob(A\given B) = \Prob(A)$$: knowing $$B$$ does not change the probability of $$A$$.
::end

::prop{title="Proposition 1.6.6 (Independence is inherited by complements)"}
If $$A$$ and $$B$$ are independent then so are $$A$$ and $$B^{c}$$, $$A^{c}$$ and $$B$$, and $$A^{c}$$ and $$B^{c}$$.
::end

::proof{title="Proof"}
$$\Prob(A\cap B^{c}) = \Prob(A) - \Prob(A\cap B) = \Prob(A) - \Prob(A)\Prob(B) = \Prob(A)(1-\Prob(B)) = \Prob(A)\Prob(B^{c}).$$ The other cases follow by symmetry and by applying the result twice. $$\blacksquare$$
::end

::def{title="Definition 1.6.7 (Mutual independence)"}
Events $$A_1,\dots,A_n$$ are **mutually independent** if for every subset $$\{i_1,\dots,i_k\}$$ of distinct indices with $$k \ge 2$$,
$$
\Prob\big(A_{i_1}\cap\cdots\cap A_{i_k}\big) = \prod_{j=1}^{k}\Prob(A_{i_j}).
$$
They are **pairwise independent** if this holds for every pair, i.e. for $$k=2$$ only.
::end

Mutual independence requires all $$2^{n}-n-1$$ product identities; pairwise independence requires only $$\binom{n}{2}$$. The next example shows the two are genuinely different.

::ex{level="3" title="Example 1.6.8 (Pairwise but not mutually independent)"}
Toss a fair coin twice and set
$$
A = \{\text{first toss is } H\},\quad B = \{\text{second toss is } H\},\quad C = \{\text{the two tosses agree}\}.
$$
Each has probability $$1/2$$. Moreover $$A\cap B = \{HH\}$$ has probability $$1/4 = \Prob(A)\Prob(B)$$; $$A\cap C = \{HH\}$$ has probability $$1/4$$; $$B\cap C = \{HH\}$$ has probability $$1/4$$. So the three events are pairwise independent. But
$$
A\cap B\cap C = \{HH\},\qquad \Prob(A\cap B\cap C) = \tfrac14 \neq \tfrac18 = \Prob(A)\Prob(B)\Prob(C).
$$
Hence they are **not** mutually independent. The intuition: $$A$$ and $$B$$ each give no information about $$C$$ alone, but together they determine it.
::end

::warn{title="Common pitfall"}
Pairwise independence is not independence. Nor does independence of $$A$$ and $$B$$ and of $$B$$ and $$C$$ imply independence of $$A$$ and $$C$$. Every time a problem says "the events are independent", check whether it means each pair, or the whole collection; only the latter lets you factorise a joint probability of three or more events.
::end

::def{title="Definition 1.6.9 (Conditional independence)"}
Events $$A$$ and $$B$$ are **conditionally independent given $$C$$** (with $$\Prob(C)>0$$) if
$$
\Prob(A\cap B \given C) = \Prob(A\given C)\Prob(B\given C).
$$
::end

Conditional independence can hold when unconditional independence fails, and conversely. The classical warning is Simpson's paradox: a treatment can look worse overall yet be better in every subgroup, because the subgroup mix differs. Conditioning on the right variable is a modelling decision with real consequences, not a technicality.

::ex{level="2" title="Example 1.6.10 (Independence of trials and the binomial count)"}
If $$n$$ trials are mutually independent with common success probability $$p$$, then for any sequence with $$k$$ successes and $$n-k$$ failures the multiplication rule gives $$p^{k}(1-p)^{n-k}$$. The number of such sequences is $$\binom{n}{k}$$ and they are disjoint, so
$$
\Prob(k \text{ successes}) = \binom{n}{k}p^{k}(1-p)^{n-k}.
$$
This is the binomial distribution, derived in Topic 2.8; the point here is that mutual independence is exactly what licenses the factorisation of each sequence probability.
::end

# Summary and key results

::key{title="Key results of this topic"}
- $$\Prob(A\given B) = \Prob(A\cap B)/\Prob(B)$$; conditioning on $$B$$ produces a genuine probability measure.
- Multiplication rule: $$\Prob(A\cap B) = \Prob(A\given B)\Prob(B)$$, iterated along a chain.
- $$A \perp B$$ iff $$\Prob(A\cap B) = \Prob(A)\Prob(B)$$; complements preserve independence.
- Mutual independence needs every sub-collection to factorise; pairwise independence is strictly weaker.
- Conditional independence is a different notion, and the two do not imply one another.
::end

::exercise{title="Exercise 1.6.1" level="1"}
$$\Prob(A)=0.5$$, $$\Prob(B)=0.4$$, $$\Prob(A\cup B)=0.7$$. Are $$A$$ and $$B$$ independent?
@@hint
Compute $$\Prob(A\cap B)$$ from inclusion–exclusion and compare with the product.
@@answer
$$\Prob(A\cap B) = 0.5+0.4-0.7 = 0.2$$, while $$\Prob(A)\Prob(B) = 0.20$$. They agree, so yes, the events are independent (this is a coincidence of the numbers, not of the union).
::end

::exercise{title="Exercise 1.6.2" level="2"}
A family has two children. Given that at least one is a boy, what is the probability that both are boys? Assume each child's sex is independent with probability $$1/2$$.
@@hint
List the four equally likely ordered outcomes and condition on the event "at least one boy".
@@answer
$$\Omega = \{BB, BG, GB, GG\}$$. Conditioning event $$\{BB,BG,GB\}$$ has probability $$3/4$$; $$\{BB\}$$ has probability $$1/4$$. The conditional probability is $$(1/4)/(3/4) = 1/3$$. (If instead you are told "the elder child is a boy", the answer is $$1/2$$: the information is different, so the answer is different.)
::end

::exercise{title="Exercise 1.6.3" level="3"}
Let $$A_1,\dots,A_n$$ be independent events with $$\Prob(A_i) = p_i$$. Show that the probability that at least one occurs is $$1 - \prod_{i=1}^{n}(1-p_i)$$, and deduce that if $$\sum_i p_i = \infty$$ and all $$p_i < 1$$ then with probability one infinitely many occur (for independent events).
@@hint
Complements and independence; then take logs of the product.
@@answer
$$\Prob(\text{none}) = \Prob\big(\bigcap_i A_i^{c}\big) = \prod_i(1-p_i)$$ by mutual independence and Proposition 1.6.6. So $$\Prob(\text{at least one}) = 1-\prod_i(1-p_i)$$. For the second part, $$\prod_{i=1}^n (1-p_i) \le \exp\big(-\sum_{i\le n}p_i\big) \to 0$$ since $$\log(1-x)\le -x$$, so the probability that none of $$A_1,\dots,A_n$$ occurs tends to 0; by continuity from above the probability that only finitely many occur is 0. This is the second Borel–Cantelli lemma in the independent case.
::end

::ref{book="TB3" sec="Ch. 1, §1.4 (Conditional Probability and Bayes Theorem) and §1.5 (Independence of Events)"}
::ref{book="TB2" sec="Ch. 2, §1.1–§1.2 (Independence) and §2.1 (Conditional probability)"}
