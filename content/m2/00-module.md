---
title: Random Variables
short: Random Variables
blurb: Random variables as measurable functions, pmfs, densities, distribution functions, moments and transformations.
objectives: Define a random variable as a measurable function and distinguish discrete, continuous and mixed types. || Derive pmfs, densities and distribution functions for the standard families. || Compute expectations, variances and moments and justify each manipulation. || Transform a random variable and obtain its distribution rigorously.
---

Module 1 built the sample space and the probability measure. Module 2 changes the object of study: instead of reasoning about sets of outcomes, we attach numbers to outcomes and study those numbers. That is what a random variable is, and it is the point at which probability becomes computable.

The module treats the definition first, as a measurable function, and then the three ways of describing its distribution: the probability mass function (discrete case), the probability density function (continuous case) and — the unified description — the cumulative distribution function. It then develops expectation, variance and moments, and closes with the transformation of random variables, where the change-of-variable technique and the distribution-function method are compared.

Along the way the module gives a full reference treatment of the thirteen distribution families named in the syllabus. Each is presented with its definition, support, mass or density, distribution function where it is useful, mean, variance, parameter interpretation and typical applications; the derivations that matter (mean and variance of the binomial, geometric and Poisson; the gamma integral and its role for the exponential, chi-square and beta) are carried out in full rather than quoted.

## Order of work

| Topic | Question it answers |
| --- | --- |
| 2.1 Definition and types | What is a random variable, and what kinds exist? |
| 2.2 Probability mass functions | How do we describe a discrete random variable? |
| 2.3 Probability density functions | How do we describe a continuous one? |
| 2.4 Expectation and variance | What is the average, and how do we measure spread? |
| 2.5 Distribution functions | What describes every random variable at once? |
| 2.6 Properties of the CDF | Which functions can be distribution functions? |
| 2.7 Transformation of random variables | What is the distribution of a function of one? |
| 2.8 The standard families | What are the named distributions and where do they come from? |

## Notation used throughout

Capital letters ($$X, Y, Z$$) denote random variables; lower case ($$x, y$$) denote points of their range. $$F_X$$ is the distribution function, $$f_X$$ the density when it exists, $$p_X$$ the mass function in the discrete case. $$\E[X]$$ is the expectation, $$\Var(X)$$ the variance. The indicator of an event $$A$$ is written $$\indicator{A}$$.
