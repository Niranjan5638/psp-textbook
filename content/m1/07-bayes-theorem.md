---
title: Bayes' Theorem
order: 7
slug: bayes-theorem
minutes: 50
kind: Theory
blurb: Inverting conditional probabilities, the odds form, sequential updating and the base-rate fallacy.
objectives: State and prove Bayes' theorem. || Use the odds form to update beliefs sequentially. || Solve diagnostic-testing and urn problems without arithmetic slips. || Recognise and explain the base-rate fallacy.
prereqs: Topic 1.6 (conditional probability); Topic 1.8 supplies the law of total probability used in the denominator.
---

# Inverting a conditional

Conditional probability is asymmetric. $$\Prob(A\given B)$$ and $$\Prob(B\given A)$$ are different numbers, related by the multiplication rule:
$$
\Prob(A\given B)\Prob(B) = \Prob(A\cap B) = \Prob(B\given A)\Prob(A).
$$
Solving for the first gives Bayes' theorem. Its content is that a probability you can compute or measure — the probability of a positive test given disease, say — determines the probability you actually want — the probability of disease given a positive test — provided you also know the prevalence.

::thm{title="Theorem 1.7.1 (Bayes' theorem)"}
Let $$B_1, \dots, B_n$$ be a partition of $$\Omega$$ into events of positive probability, and let $$A$$ be an event with $$\Prob(A) > 0$$. Then for each $$i$$,
$$
\Prob(B_i \given A) = \frac{\Prob(A \given B_i)\,\Prob(B_i)}{\sum_{j=1}^{n}\Prob(A\given B_j)\,\Prob(B_j)}.
$$
::end

::proof{title="Proof"}
By definition of conditional probability,
$$
\Prob(B_i\given A) = \frac{\Prob(B_i \cap A)}{\Prob(A)}.
$$
The numerator is $$\Prob(A\given B_i)\Prob(B_i)$$ by the multiplication rule. For the denominator, the sets $$A \cap B_j$$ are pairwise disjoint with union $$A$$ (because the $$B_j$$ partition $$\Omega$$), so countable additivity gives
$$
\Prob(A) = \sum_{j=1}^{n}\Prob(A\cap B_j) = \sum_{j=1}^{n}\Prob(A\given B_j)\Prob(B_j).
$$
Substituting both gives the formula. $$\blacksquare$$
::end

The denominator is the law of total probability applied to $$A$$; Topic 1.8 develops it in full. The numerator is the probability of the joint event "hypothesis $$i$$ and data $$A$$". Bayes' theorem is therefore the statement that
$$
\text{posterior} = \frac{\text{likelihood}\times\text{prior}}{\text{evidence}},
$$
with the evidence normalising the posterior so that the probabilities over $$i$$ sum to one.

# The odds form

Dividing the formula for $$i$$ by the formula for $$k$$ cancels the denominator:
$$
\frac{\Prob(B_i\given A)}{\Prob(B_k\given A)} = \frac{\Prob(A\given B_i)}{\Prob(A\given B_k)}\cdot\frac{\Prob(B_i)}{\Prob(B_k)}.
$$
Posterior odds equal prior odds times the **likelihood ratio**. This form is what makes sequential updating easy: after observing $$A_1$$, the posterior odds become the prior odds for the next observation, and the likelihood ratios multiply. The order of the observations does not matter, a fact that follows from the commutativity of multiplication and is worth verifying in the exercises.

::ex{level="2" title="Example 1.7.2 (A diagnostic test and the base-rate fallacy)"}
A disease affects $$1\%$$ of a population. A test is positive in $$99\%$$ of diseased people and in $$5\%$$ of healthy people. Given a positive test, what is the probability of disease?

Let $$D$$ be "diseased" and $$+$$ the positive test. Then $$\Prob(D) = 0.01$$, $$\Prob(+\given D) = 0.99$$, $$\Prob(+\given D^{c}) = 0.05$$, and
$$
\Prob(+\mid D)\Prob(D) = 0.99 \times 0.01 = 0.0099,
$$
$$
\Prob(+\mid D^{c})\Prob(D^{c}) = 0.05 \times 0.99 = 0.0495.
$$
The evidence is $$0.0099 + 0.0495 = 0.0594$$, so
$$
\Prob(D \given +) = \frac{0.0099}{0.0594} \approx 0.1667.
$$
Despite a test that is $$99\%$$ sensitive, only about one positive result in six is a true positive: the healthy majority produces more false positives in absolute terms. In odds form, prior odds $$1:99$$ are multiplied by the likelihood ratio $$0.99/0.05 = 19.8$$, giving posterior odds $$19.8:99 \approx 1:5$$, i.e. probability $$\approx 1/6$$.
::end

::warn{title="Common pitfall (the base-rate fallacy)"}
Equating $$\Prob(+\given D)$$ with $$\Prob(D\given +)$$ is the most common error in applied probability, and it is not a small one: here it turns $$16.7\%$$ into $$99\%$$. The confusion is a confusion of direction, and the cure is to write the two conditional probabilities down side by side before computing anything.
::end

::ex{level="2" title="Example 1.7.3 (Two urns, one draw)"}
Urn 1 holds 2 red and 3 blue balls; urn 2 holds 4 red and 1 blue. An urn is chosen by a fair coin and one ball is drawn: it is red. What is the probability the urn was urn 1?

$$\Prob(R\given U_1) = 2/5$$, $$\Prob(R\given U_2) = 4/5$$, priors $$1/2$$ each. So
$$
\Prob(U_1\given R) = \frac{(2/5)(1/2)}{(2/5)(1/2)+(4/5)(1/2)} = \frac{2}{2+4} = \frac13.
$$
The posterior moved against urn 1 because urn 2 is twice as likely to produce red.
::end

::ex{level="3" title="Example 1.7.4 (Monty Hall, computed)"}
Three doors, one prize. The contestant picks door 1. The host, who knows where the prize is and always opens a losing door among the two not chosen, opens door 3 and offers the switch. What is the probability of winning by switching?

Let $$P_i$$ be "prize behind door $$i$$", with prior $$1/3$$ each, and $$H_3$$ the event "host opens door 3". Then $$\Prob(H_3\given P_1) = 1/2$$ (the host chooses at random between doors 2 and 3 when both lose), $$\Prob(H_3 \given P_2) = 1$$ (door 3 is the only losing door available), and $$\Prob(H_3\given P_3) = 0$$ (the host never opens the prize door). Hence
$$
\Prob(P_1\given H_3) = \frac{(1/2)(1/3)}{(1/2)(1/3) + 1\cdot(1/3) + 0} = \frac{1/6}{1/2} = \frac13,
\qquad \Prob(P_2\given H_3) = \frac{1/3}{1/2} = \frac23.
$$
Switching wins with probability $$2/3$$. The subtlety is entirely in $$\Prob(H_3\given P_1) = 1/2$$: the host's behaviour, not the prize's location, is the source of the asymmetry. If the host opened a door at random and happened to reveal a loss, the answer would be $$1/2$$ — a different experiment with the same superficial description.
::end

::remark{title="Prior sensitivity"}
Bayes' theorem is not controversial as mathematics; disagreement about its use is disagreement about priors. In Example 1.7.2 the posterior is roughly the prior odds scaled by the likelihood ratio, so an error in the prevalence propagates directly. Reporting the posterior without the prior, or with an unstated prior, is incomplete: the same data support different conclusions under different background assumptions.
::end

# Summary and key results

::key{title="Key results of this topic"}
- $$\Prob(B_i\given A) = \Prob(A\given B_i)\Prob(B_i)\big/\sum_j\Prob(A\given B_j)\Prob(B_j)$$.
- Posterior odds $$=$$ prior odds $$\times$$ likelihood ratio; sequential updating multiplies likelihood ratios.
- Rare conditions produce low posterior probabilities even with accurate tests; always include the base rate.
- The host's (or informant's) protocol is part of the model, not a detail: it changes conditional probabilities.
::end

::exercise{title="Exercise 1.7.1" level="1"}
In Example 1.7.2, what is $$\Prob(D\given +)$$ if the prevalence rises to $$10\%$$?
@@hint
Keep the likelihoods, change the prior.
@@answer
Numerator $$0.99\times 0.10 = 0.099$$; evidence $$0.099 + 0.05\times 0.90 = 0.099+0.045 = 0.144$$; posterior $$0.099/0.144 = 0.6875$$.
::end

::exercise{title="Exercise 1.7.2" level="2"}
Two coins: one fair, one double-headed. A coin is chosen at random and tossed three times, all heads. What is the probability it is the double-headed coin?
@@hint
Likelihood ratio $$8$$; prior odds $$1:1$$.
@@answer
$$\Prob(3H\given \text{fair}) = 1/8$$, $$\Prob(3H\given \text{double}) = 1$$, priors $$1/2$$. Posterior $$= \frac{1}{1+1/8} = 8/9$$. In odds form, prior odds $$1:1$$ times likelihood ratio $$8:1$$ gives $$8:1$$.
::end

::exercise{title="Exercise 1.7.3" level="3"}
Show that Bayes' theorem applied twice is the same as applying it once to the combined data: for events $$A_1, A_2$$ conditionally independent given each $$B_i$$,
$$
\Prob(B_i\given A_1\cap A_2) \propto \Prob(A_1\given B_i)\Prob(A_2\given B_i)\Prob(B_i).
$$
@@hint
Apply Bayes with data $$A_1$$, then again with data $$A_2$$ using the first posterior as prior; use conditional independence to factorise $$\Prob(A_1\cap A_2\given B_i)$$.
@@answer
By Bayes with data $$A_1\cap A_2$$, $$\Prob(B_i\given A_1\cap A_2) \propto \Prob(A_1\cap A_2\given B_i)\Prob(B_i)$$. Conditional independence gives $$\Prob(A_1\cap A_2\given B_i) = \Prob(A_1\given B_i)\Prob(A_2\given B_i)$$. Hence the display. Iterating the two-step update reproduces the same expression, so sequential and batch updating agree — provided the conditional independence assumption holds.
::end

::ref{book="TB3" sec="Ch. 1, §1.4 (Conditional Probability and Bayes Theorem)"}
::ref{book="TB2" sec="Ch. 2, §2.6 (Bayes' formula) and §2.2 (Multiplication rule and trees)"}
