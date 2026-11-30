---
title: Multiple Random Variables
short: Multiple Random Variables
blurb: Joint, marginal and conditional distributions, Jacobians, convolution, generating functions and joint moments.
objectives: Work with joint mass functions, joint densities and joint distribution functions. || Derive marginals and conditional distributions and test independence. || Apply the change-of-variables theorem with Jacobians to transformations of random vectors. || Compute convolutions, joint moments, moment generating functions and characteristic functions.
---

Real problems rarely involve a single quantity. A portfolio has many returns, a signal has noise added to it, a queue has arrival and service times. Module 3 develops the machinery for several random variables at once.

The organising idea is the joint distribution: the probability law of the vector $$(X_1, \dots, X_n)$$. Everything else is derived from it. Marginals come from integrating or summing out unwanted coordinates; conditional distributions come from dividing by the marginal; independence is the factorisation of the joint law; and transformations are handled by the multivariable change-of-variables theorem, whose bookkeeping device is the Jacobian determinant.

The module also develops the two transform tools that make sums tractable: moment generating functions and characteristic functions. Characteristic functions are emphasised because they exist for every random variable, while moment generating functions need not, and because they convert convolution into multiplication — the technique behind the central limit theorem of Module 4.

## Order of work

| Topic | Question it answers |
| --- | --- |
| 3.1 Joint distributions | How is the law of a vector specified? |
| 3.2 Marginal and conditional distributions | What does one coordinate look like, given the others? |
| 3.3 Independence of random variables | When does the joint law factorise? |
| 3.4 Functions of random variables | How do we get the distribution of a function of a vector? |
| 3.5 Jacobians and change of variables | What replaces the one-dimensional density formula? |
| 3.6 Convolution | What is the law of a sum? |
| 3.7 Joint moments, covariance and correlation | How do two variables move together? |
| 3.8 Moment generating functions | Which transform multiplies under addition? |
| 3.9 Characteristic functions | What if the mgf does not exist? |
