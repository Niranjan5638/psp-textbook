---
title: Properties of Probability Measures
order: 5
slug: properties-of-probability-measures
minutes: 45
kind: Theory
blurb: Monotonicity, subadditivity, inclusion-exclusion, continuity from below and above, and the Borel-Cantelli seed.
objectives: Prove the standard consequences of the axioms. || Use continuity of probability measures to compute limits of events. || Apply Boole's and Bonferroni's inequalities to bound probabilities. || Explain why countable additivity is needed for continuity.
prereqs: Topic 1.3 (axioms); limits of real sequences; limits of sets.
---

# What follows from the axioms

The axioms are three short statements. Their consequences are the working rules of probability, and every one of them is proved here rather than asserted. The list is worth knowing as a list, because in an examination the marks are usually for citing the right property at the right step.

# Limits of sets

::def{title="Definition 1.5.1 (Monotone limits, liminf and limsup)"}
Let $$A_1, A_2, \dots$$ be events.

- If $$A_1 \subseteq A_2 \subseteq \cdots$$ the sequence is **increasing**, and its limit is $$\lim_n A_n = \bigcup_{n\ge1}A_n$$.
- If $$A_1 \supseteq A_2 \supseteq \cdots$$ the sequence is **decreasing**, and its limit is $$\lim_n A_n = \bigcap_{n\ge1}A_n$$.
- In general, $$\liminf_n A_n = \bigcup_{n\ge1}\bigcap_{m\ge n}A_m$$ is the event that $$A_n$$ occurs for all sufficiently large $$n$$, and $$\limsup_n A_n = \bigcap_{n\ge1}\bigcup_{m\ge n}A_m$$ is the event that $$A_n$$ occurs infinitely often, written $$\{A_n \text{ i.o.}\}$$.
::end

# Basic properties

::thm{title="Theorem 1.5.2 (Consequences of the axioms)"}
For events $$A, B, A_1, A_2, \dots$$ in a probability space:

1. $$\Prob(\emptyset) = 0$$;
2. $$\Prob(A^{c}) = 1 - \Prob(A)$$;
3. **monotonicity:** if $$A \subseteq B$$ then $$\Prob(A) \le \Prob(B)$$;
4. **inclusion–exclusion:** $$\Prob(A \cup B) = \Prob(A) + \Prob(B) - \Prob(A\cap B)$$;
5. **subadditivity (Boole):** $$\Prob\big(\bigcup_{n\ge1}A_n\big) \le \sum_{n\ge1}\Prob(A_n)$$;
6. $$\Prob(A \setminus B) = \Prob(A) - \Prob(A\cap B)$$.
::end

::proof{title="Proof"}
(1) Apply countable additivity to $$A_1 = \Omega$$, $$A_n = \emptyset$$ for $$n \ge 2$$: $$1 = \Prob(\Omega) = 1 + \sum_{n\ge2}\Prob(\emptyset)$$, so $$\Prob(\emptyset) = 0$$.

(2) $$\Omega = A \cup A^{c}$$ is a disjoint union, so $$1 = \Prob(A) + \Prob(A^{c})$$.

(3) $$B = A \cup (B\setminus A)$$ disjointly, so $$\Prob(B) = \Prob(A) + \Prob(B\setminus A) \ge \Prob(A)$$.

(4) Write $$A\cup B = A \cup (B\setminus A)$$ and $$B = (A\cap B)\cup(B\setminus A)$$, both disjoint. Then $$\Prob(A\cup B) = \Prob(A) + \Prob(B\setminus A)$$ and $$\Prob(B\setminus A) = \Prob(B) - \Prob(A\cap B)$$; substitute.

(6) That substitution is exactly the second identity of (4).

(5) Let $$B_1 = A_1$$ and $$B_n = A_n \setminus \bigcup_{k<n}A_k$$. The $$B_n$$ are disjoint, $$\bigcup_n B_n = \bigcup_n A_n$$, and $$B_n \subseteq A_n$$ so $$\Prob(B_n)\le\Prob(A_n)$$ by (3). Hence
$$
\Prob\Big(\bigcup_n A_n\Big) = \sum_n \Prob(B_n) \le \sum_n \Prob(A_n). \qquad \blacksquare
$$
::end

::ex{level="1" title="Example 1.5.3 (Bonferroni's inequality)"}
From (5), $$\Prob\big(\bigcap_{i=1}^{n}A_i\big) = 1 - \Prob\big(\bigcup_i A_i^{c}\big) \ge 1 - \sum_i \Prob(A_i^{c})$$. So if each of 10 components fails with probability $$0.02$$, the system works with probability at least $$1 - 0.2 = 0.8$$, whatever the dependence between failures. The bound is crude but assumption-free, which is why it is used in reliability engineering.
::end

# Continuity of probability measures

::thm{title="Theorem 1.5.4 (Continuity from below and from above)"}
Let $$A_1, A_2, \dots$$ be events.

1. If $$A_n \uparrow A$$ (increasing with union $$A$$) then $$\Prob(A_n) \to \Prob(A)$$.
2. If $$A_n \downarrow A$$ (decreasing with intersection $$A$$) then $$\Prob(A_n) \to \Prob(A)$$.
::end

::proof{title="Proof"}
(1) Set $$B_1 = A_1$$ and $$B_n = A_n \setminus A_{n-1}$$ for $$n \ge 2$$. The $$B_n$$ are pairwise disjoint with $$\bigcup_{n=1}^{N}B_n = A_N$$ and $$\bigcup_{n\ge1}B_n = A$$. Countable additivity gives
$$
\Prob(A) = \sum_{n\ge1}\Prob(B_n) = \lim_{N\to\infty}\sum_{n=1}^{N}\Prob(B_n) = \lim_{N\to\infty}\Prob(A_N),
$$
the limit existing because the series has non-negative terms and finite sum.

(2) Apply (1) to the increasing sequence $$A_n^{c} \downarrow A^{c}$$:
$$
\Prob(A_n) = 1 - \Prob(A_n^{c}) \to 1 - \Prob(A^{c}) = \Prob(A). \qquad \blacksquare
$$
::end

::ex{level="2" title="Example 1.5.5 (A limit that uses continuity)"}
A fair coin is tossed repeatedly. Let $$A_n$$ be the event that the first $$n$$ tosses are all heads. Then $$A_n \downarrow A = \bigcap_n A_n = \{\text{all tosses are heads}\}$$ and $$\Prob(A_n) = 2^{-n} \to 0$$, so $$\Prob(A) = 0$$: the probability of an infinite run of heads is zero. This is the simplest instance of the pattern behind the first Borel–Cantelli lemma (Topic 4.8).
::end

::thm{title="Theorem 1.5.6 (General countable subadditivity and the $\limsup$ bound)"}
For any events $$A_1, A_2, \dots$$,
$$
\Prob\Big(\limsup_n A_n\Big) \le \lim_{n\to\infty}\Prob\Big(\bigcup_{m \ge n}A_m\Big) \le \limsup_{n\to\infty}\sum_{m\ge n}\Prob(A_m).
$$
In particular, if $$\sum_n \Prob(A_n) < \infty$$ then $$\Prob(A_n \text{ i.o.}) = 0$$.
::end

::proof{title="Proof"}
Put $$U_n = \bigcup_{m\ge n}A_m$$, so $$U_n \downarrow \limsup_n A_n$$. By continuity from above, $$\Prob(\limsup_n A_n) = \lim_n \Prob(U_n)$$. By Boole's inequality, $$\Prob(U_n) \le \sum_{m \ge n}\Prob(A_m)$$. Taking limits gives the stated bounds; if the tail sums tend to zero, the probability of infinitely many occurrences is zero. $$\blacksquare$$
::end

::remark{title="Where this is heading"}
Theorem 1.5.6 is one half of the first Borel–Cantelli lemma, proved here as a consequence of continuity. The converse half — that divergence of the sum forces probability one when the events are independent — needs the second Borel–Cantelli lemma and is proved in Topic 4.8. Together they are the standard tool for almost-sure statements about sequences.
::end

::warn{title="Common pitfall"}
Continuity fails for finitely additive set functions, and that failure is not exotic: it is exactly the "finitely additive but not countably additive" example of Topic 1.3. If a proof uses $$\lim_n \Prob(A_n) = \Prob(\lim_n A_n)$$, it must be justified by monotonicity of the sequence and countable additivity. For non-monotone sequences the corresponding statement can be false, and only the inequality of Theorem 1.5.6 survives.
::end

# Summary and key results

::key{title="Key results of this topic"}
- $$\Prob(\emptyset)=0$$, $$\Prob(A^c)=1-\Prob(A)$$, monotonicity, $$\Prob(A\setminus B) = \Prob(A)-\Prob(A\cap B)$$.
- Inclusion–exclusion for two events; Boole's inequality for any countable union.
- Continuity from below and above for monotone sequences, with proofs by disjointification.
- $$\Prob(\limsup_n A_n) \le \lim_n\sum_{m\ge n}\Prob(A_m)$$; finite total mass forces probability zero for infinitely many occurrences.
::end

::exercise{title="Exercise 1.5.1" level="1"}
Events satisfy $$\Prob(A_n) = 1 - 1/n$$ with $$A_n \uparrow A$$. What is $$\Prob(A)$$? What if instead $$A_n \downarrow A$$ with the same probabilities?
@@hint
Apply continuity in the direction that matches monotonicity.
@@answer
Increasing: $$\Prob(A) = \lim_n(1-1/n) = 1$$. Decreasing with $$\Prob(A_n) = 1-1/n$$ is impossible for a decreasing sequence tending to $$A$$ unless the probabilities also decrease, but here they increase; if instead $$\Prob(A_n) = 1/n$$ and $$A_n\downarrow A$$ then $$\Prob(A) = \lim 1/n = 0$$.
::end

::exercise{title="Exercise 1.5.2" level="2"}
Show that $$\Prob(A\triangle B) = \Prob(A) + \Prob(B) - 2\Prob(A\cap B)$$, and deduce that the map $$d(A,B) = \Prob(A\triangle B)$$ satisfies the triangle inequality.
@@hint
$$A \triangle B = (A\setminus B)\cup(B\setminus A)$$ disjointly.
@@answer
Disjointness gives $$\Prob(A\triangle B) = \Prob(A\setminus B) + \Prob(B\setminus A) = [\Prob(A)-\Prob(A\cap B)] + [\Prob(B)-\Prob(A\cap B)]$$, which is the identity. For the triangle inequality, $$A\triangle C \subseteq (A\triangle B)\cup(B\triangle C)$$ (check by cases on membership), so by subadditivity $$d(A,C)\le d(A,B)+d(B,C)$$.
::end

::exercise{title="Exercise 1.5.3" level="3"}
Let $$A_n$$ be events with $$\Prob(A_n) = 1/n^2$$. Show that $$\Prob(A_n \text{ i.o.}) = 0$$. Then show that if $$\Prob(A_n) = 1/n$$ the argument fails, and explain what additional hypothesis (independence) would settle it.
@@hint
Sum the tail: $$\sum_{m\ge n} m^{-2} \approx 1/n$$.
@@answer
$$\sum_n n^{-2} = \pi^2/6 < \infty$$, so the tail $$\sum_{m\ge n}m^{-2}\to 0$$ and Theorem 1.5.6 gives probability zero. For $$\Prob(A_n) = 1/n$$ the harmonic series diverges, so the bound is vacuous. With independence, the second Borel–Cantelli lemma gives $$\Prob(A_n \text{ i.o.}) = 1$$ because $$\prod_n(1-1/n) = 0$$.
::end

::ref{book="TB3" sec="Ch. 1, §1.2 (Probability Axioms: Theorems 6 and its corollary on continuity)"}
::ref{book="TB2" sec="Ch. 1, §2.5 (Some properties of probability measures) and §2.6 (Continuity)"}
