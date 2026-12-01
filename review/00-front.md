# How this handbook is organised

Five modules, each in the same order: a **cram sheet** (one page, everything you must have at your
fingertips), the **definitions** you may be asked to state, the **theorems** with their hypotheses,
the **formula sheet**, the **standard methods** (recipes), **worked exam problems**, the **traps** that
cost marks, and **rapid revision** questions with answers.

Everything here is drawn from the same sources as the full textbook, and the definitions, theorems,
formulas and traps are generated from the same data, so the two can never disagree. Where the
handbook compresses, it compresses prose — never a hypothesis, a condition or a formula.

# Notation used throughout

| Symbol | Meaning |
| --- | --- |
| $\Omega,\ \mathcal{F},\ \Prob$ | sample space, sigma-algebra of events, probability measure |
| $A^{c},\ A\setminus B,\ A\triangle B$ | complement, difference, symmetric difference |
| $\indicator{A}$ | indicator of the event $A$ (1 on $A$, 0 off it) |
| $X, Y, \mathbf{X}$ | random variable, random vector |
| $F_X,\ f_X,\ p_X$ | distribution function, density, mass function |
| $\E,\ \Var,\ \Cov,\ \Corr$ | expectation, variance, covariance, correlation |
| $M_X,\ \varphi_X$ | moment generating function, characteristic function |
| $\normal(\mu,\sigma^{2}),\ \Exp(\lambda),\ \Gam(\alpha,\lambda)$ | normal, exponential, gamma (rate $\lambda$) |
| $\Bin(n,p),\ \Poi(\lambda),\ \Geom(p),\ \Unif(a,b)$ | binomial, Poisson, geometric, uniform |
| $\dto,\ \pto,\ \asto$ | convergence in distribution, in probability, almost surely |
| $P,\ \pi,\ p_{ij}^{(n)}$ | transition matrix, stationary distribution, $n$-step transition |
| $\Lambda(t)$ | cumulative intensity $\int_0^{t}\lambda(u)\,\mathrm{d}u$ |

**Three conventions to check before you write anything.** (i) The geometric law counts the *trial* of
the first success, support $\{1,2,\dots\}$. (ii) The gamma is parameterised by a **rate** $\lambda$, so
$\E X=\alpha/\lambda$. (iii) $F(x)=\Prob(X\le x)$, so $F$ is right-continuous and
$\Prob(X=a)=F(a)-F(a^{-})$.

# The five modules in one paragraph each

**Module 1** builds the object everything else lives on: a probability space $(\Omega,\mathcal{F},\Prob)$,
with countable additivity as the working axiom. Counting turns the axioms into numbers on finite
spaces; conditioning and independence turn numbers into inference; Bayes and the law of total
probability turn inference into computation.

**Module 2** replaces sets by numbers. A random variable is a measurable function; its law is described
by a pmf, a density, or — always — a distribution function. Expectation is a weighted average with
linearity as its engine; variance measures spread; transformation rules move a law from $X$ to $g(X)$.

**Module 3** handles several variables at once. The joint law is primary: marginals integrate it,
conditionals divide it, independence factorises it, Jacobians transform it, convolution adds it, and
generating functions turn sums into products.

**Module 4** is where probability becomes analysis. Conditional expectation is a projection; four modes
of convergence are genuinely different; the laws of large numbers locate the sample mean and the
central limit theorem describes its fluctuation, with Berry–Esseen bounding the error.

**Module 5** adds time. Stationarity and ergodicity make one long run informative; Markov chains reduce
dependence to a transition matrix; the Poisson process is the canonical model of random events in
continuous time, homogeneous or not.
