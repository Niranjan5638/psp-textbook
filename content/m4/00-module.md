---
title: Expectation
short: Expectation
blurb: Conditional expectation, regression, modes of convergence, laws of large numbers, Borel-Cantelli and the central limit theorem.
objectives: Define conditional expectation given an event, a random variable and a sigma-algebra, and use its properties. || Derive optimal predictors and interpret regression as projection. || Distinguish the four modes of convergence and prove their relationships. || State and prove the weak and strong laws of large numbers under explicit hypotheses. || Apply the central limit theorem and quantify its error with the Berry-Esseen bound.
---

This is the module where probability becomes analysis. Everything before it computed with finite or fixed objects; here we ask what happens as the number of observations grows, and the answers require careful definitions of convergence.

Four notions of convergence are in play — almost sure, in probability, in distribution and in $$L^p$$ — and they are genuinely different. A sequence can converge in probability but not almost surely; it can converge in distribution but not in probability; and $$L^1$$ convergence neither implies nor is implied by almost sure convergence without extra hypotheses. The module treats each implication that does hold, with proof, and each that fails, with a counterexample. That is the standard the syllabus sets, and it is the standard this module keeps.

The chapter on conditional expectation is the other half. Conditional expectation given a sigma-algebra is not a formula but a characterisation — a Radon-Nikodym derivative — and the syllabus material on regression and prediction is best understood as the $$L^2$$ projection onto the information available. Once that is in place, the tower property, the law of total expectation and the law of total variance are one-line consequences rather than separate facts to memorise.

## Order of work

| Topic | Question it answers |
| --- | --- |
| 4.1 Conditional expectation | What is the best guess given information? |
| 4.2 Properties and applications | How does conditioning interact with sums, limits and independence? |
| 4.3 Regression and prediction | What is the optimal predictor, and in what sense optimal? |
| 4.4 Modes of convergence | What can "$$X_n \to X$$" mean? |
| 4.5 Relationships among modes | Which convergences imply which? |
| 4.6 Weak law of large numbers | When does the sample mean settle down in probability? |
| 4.7 Strong law of large numbers | When does it settle down almost surely? |
| 4.8 Borel-Cantelli lemmas | When does an event happen infinitely often? |
| 4.9 Central limit theorem | What is the shape of the fluctuation? |
| 4.10 Normal approximation and Berry-Esseen | How large is the error in the normal approximation? |
