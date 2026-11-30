---
title: Review of Probability Concepts
short: Probability Concepts
blurb: The measure-theoretic foundations of probability, counting, conditioning and Bayes' theorem.
objectives: State the axioms of a probability space and derive their consequences. || Count outcomes correctly in finite sample spaces. || Compute conditional probabilities and test independence rigorously. || Apply the law of total probability and Bayes' theorem to realistic inference problems.
---

Probability theory begins with a question that looks innocent and turns out to be deep: what exactly is a "random experiment", and what does it mean to assign it a number called probability? Module 1 answers that question carefully, because every later result — the distribution of a random variable, the convergence of an estimator, the limiting behaviour of a Markov chain — inherits its meaning from the structure built here.

The module follows the official syllabus in order. It starts with the probability space as a mathematical triple, separates the three ingredients (sample space, event space, measure) so that each can be examined on its own, then develops counting, the consequences of the axioms, conditioning, independence, Bayes' theorem and the law of total probability. The treatment is measure-theoretic where the syllabus requires it (sigma-algebras, countable additivity, continuity of measures) and deliberately concrete where intuition matters more (dice, cards, urns, reliability).

## What you need before you start

Comfort with sets and their operations (union, intersection, complement, difference, De Morgan's laws), with countable and uncountable sets, and with limits of real sequences. Familiarity with the idea of a limit of a sequence of sets helps for Section 1.5; it is introduced there from scratch.

## How the module is organised

| Topic | Question it answers |
| --- | --- |
| 1.1 Probability spaces | What is the object we are assigning probabilities to? |
| 1.2 Sample space | What are the possible outcomes, and how do we describe them? |
| 1.3 Events and probability measures | Which collections of outcomes may be assigned probabilities, and by what rule? |
| 1.4 Combinatorial methods | How do we count when the outcomes are equally likely? |
| 1.5 Properties of probability measures | What follows from the axioms, and how do we compute with them? |
| 1.6 Conditional probability and independence | How does information change probability, and when does it not? |
| 1.7 Bayes' theorem | How do we invert a conditional probability? |
| 1.8 Total probability | How do we average over a partition of the possibilities? |

## The one idea to carry forward

A probability is a *measure*: a function on a collection of sets that is additive over countable disjoint unions and assigns total mass one. Almost every "obvious" fact about probability — that $$\Prob(A^c) = 1 - \Prob(A)$$, that probabilities are continuous from below, that a limit of events has the limit probability — is a consequence of that single property. When a proof later in the course feels like it is doing bookkeeping with sets, it is: the content was settled here.
