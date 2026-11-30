---
title: Definition and Types of Random Variables
order: 1
slug: definition-and-types
minutes: 50
kind: Theory
blurb: Random variables as measurable functions, the induced distribution, and the discrete/continuous/mixed trichotomy.
objectives: Define a random variable as a measurable function and verify measurability in examples. || Derive the induced distribution (pushforward) of a random variable. || Classify random variables as discrete, continuous or mixed and justify the classification. || Show that a Borel function of a random variable is again a random variable.
prereqs: Module 1, in particular Topics 1.1 and 1.3.
---

# From outcomes to numbers

Probability theory becomes quantitative when we attach numbers to outcomes. The number of heads in ten tosses, the lifetime of a component, the return on a portfolio: each is a function of the underlying outcome, and each inherits a probability law from the probability measure on the sample space. The formal name for such a function is a random variable.

::def{title="Definition 2.1.1 (Random variable)"}
Let $$(\Omega, \mathcal{F}, \Prob)$$ be a probability space and $$(\mathbb{R}, \mathcal{B}(\mathbb{R}))$$ the real line with its Borel sigma-algebra. A **random variable** is a function $$X : \Omega \to \mathbb{R}$$ such that
$$
X^{-1}(B) = \{\omega \in \Omega : X(\omega) \in B\} \in \mathcal{F}
\qquad\text{for every } B \in \mathcal{B}(\mathbb{R}).
$$
Such a function is also called **measurable** (with respect to $$\mathcal{F}$$), and the condition is written $$\{X \in B\} \in \mathcal{F}$$ for short.
::end

The requirement is exactly what is needed to make $$\Prob(X \in B)$$ meaningful: the set $$\{X \in B\}$$ must be an event before it can be assigned a probability. This is why the definition of a random variable is inseparable from the definition of the event space. In an elementary course the condition is invisible, because every set one writes down is measurable; in a proof it is the first thing to check.

::prop{title="Proposition 2.1.2 (Checking measurability on generators)"}
If $$\sigma(\mathcal{C}) = \mathcal{B}(\mathbb{R})$$ then $$X$$ is a random variable if and only if $$\{X \le x\} \in \mathcal{F}$$ for every $$x \in \mathbb{R}$$.
::end

::proof{title="Proof"}
Necessity is clear since $$(-\infty, x]$$ is Borel. For sufficiency, let
$$
\mathcal{D} = \{B \in \mathcal{B}(\mathbb{R}) : X^{-1}(B) \in \mathcal{F}\}.
$$
Then $$\mathcal{D}$$ contains $$\mathbb{R}$$ (since $$X^{-1}(\mathbb{R}) = \Omega \in \mathcal{F}$$), is closed under complementation ($$X^{-1}(B^{c}) = (X^{-1}(B))^{c}$$), and is closed under countable unions ($$X^{-1}(\bigcup_n B_n) = \bigcup_n X^{-1}(B_n)$$). So $$\mathcal{D}$$ is a sigma-algebra on $$\mathbb{R}$$. It contains every half-line $$(-\infty,x]$$, hence contains the sigma-algebra they generate, which is $$\mathcal{B}(\mathbb{R})$$. Therefore $$\mathcal{D} = \mathcal{B}(\mathbb{R})$$ and $$X$$ is measurable. $$\blacksquare$$
::end

# The induced distribution

::def{title="Definition 2.1.3 (Distribution of a random variable)"}
The **distribution** (or **law**) of $$X$$ is the probability measure $$\Prob_X$$ on $$(\mathbb{R}, \mathcal{B}(\mathbb{R}))$$ defined by
$$
\Prob_X(B) = \Prob(X \in B) = \Prob\big(\{\omega : X(\omega)\in B\}\big), \qquad B \in \mathcal{B}(\mathbb{R}).
$$
$$\Prob_X$$ is the **pushforward** of $$\Prob$$ under $$X$$: it transports the measure from the abstract sample space to the real line.
::end

::prop{title="Proposition 2.1.4 ($\Prob_X$ is a probability measure)"}
$$\Prob_X$$ satisfies the three axioms.
::end

::proof{title="Proof"}
$$\Prob_X(\mathbb{R}) = \Prob(X \in \mathbb{R}) = \Prob(\Omega) = 1$$. Non-negativity is inherited. If $$B_1, B_2,\dots$$ are disjoint Borel sets then the events $$\{X \in B_n\}$$ are disjoint with union $$\{X \in \bigcup_n B_n\}$$, so countable additivity of $$\Prob$$ gives $$\Prob_X(\bigcup_n B_n) = \sum_n \Prob_X(B_n)$$. $$\blacksquare$$
::end

The practical consequence is decisive: *questions about $$X$$ depend only on $$\Prob_X$$, never on the underlying $$\Omega$$*. Two completely different experiments that induce the same distribution are interchangeable for every probabilistic purpose. This is why one may speak of "a binomial random variable" without saying which coin was tossed how many times.

::ex{level="1" title="Example 2.1.5 (Indicator and simple random variables)"}
For an event $$A$$, the **indicator** $$\indicator{A}(\omega) = 1$$ if $$\omega \in A$$ and $$0$$ otherwise, is a random variable: $$\{X \le x\}$$ is $$\emptyset$$ for $$x<0$$, $$A^{c}$$ for $$0 \le x < 1$$, and $$\Omega$$ for $$x \ge 1$$. Its distribution puts mass $$\Prob(A)$$ at $$1$$ and $$1-\Prob(A)$$ at $$0$$. More generally, if $$A_1,\dots,A_n$$ partition $$\Omega$$ and $$X = \sum_{k=1}^{n}c_k\indicator{A_k}$$ with distinct constants $$c_k$$, then $$X$$ is a random variable taking the value $$c_k$$ with probability $$\Prob(A_k)$$.
::end

::ex{level="2" title="Example 2.1.6 (A function of a random variable)"}
Let $$X$$ be a random variable and $$g : \mathbb{R} \to \mathbb{R}$$ Borel measurable (for instance continuous, or monotone, or a step function with countably many steps). Then $$Y = g(X)$$ is a random variable, because for $$B \in \mathcal{B}(\mathbb{R})$$,
$$
\{Y \in B\} = \{g(X) \in B\} = \{X \in g^{-1}(B)\} \in \mathcal{F},
$$
using that $$g^{-1}(B)$$ is Borel. Its distribution is the pushforward of $$\Prob_X$$ under $$g$$. This is the general principle behind every transformation result in Topic 2.7.
::end

::ex{level="3" title="Example 2.1.7 (A non-measurable function)"}
Take $$\Omega = [0,1]$$ with $$\mathcal{F} = \mathcal{B}([0,1])$$ and let $$V \subseteq [0,1]$$ be a Vitali set, which is not Borel. Then $$\indicator{V}$$ is not a random variable: $$\{X = 1\} = V \notin \mathcal{F}$$, so $$\Prob(X = 1)$$ has no meaning. The point of the example is not pathology for its own sake but the discipline it enforces: measurability is a hypothesis, and constructions that use the axiom of choice can violate it. In this textbook every set defined by an explicit formula is Borel.
::end

# Discrete, continuous and mixed

::def{title="Definition 2.1.8 (Types of random variable)"}
A random variable $$X$$ is

- **discrete** if there is a finite or countable set $$S \subseteq \mathbb{R}$$ with $$\Prob(X \in S) = 1$$;
- **continuous** (or **absolutely continuous**) if there is a non-negative Borel function $$f$$ with $$\Prob(X \in B) = \int_B f(x)\,\mathrm{d}x$$ for all Borel $$B$$;
- **mixed** if it is neither, equivalently if its distribution is a non-trivial convex combination of a discrete and a continuous part;
- **singular** if it is continuous in the sense that $$\Prob(X = x) = 0$$ for all $$x$$, yet not absolutely continuous — the Cantor distribution is the standard example.
::end

::ex{level="2" title="Example 2.1.9 (A mixed random variable)"}
A component's lifetime is $$0$$ if it is faulty on arrival, which happens with probability $$p$$; otherwise it has an exponential lifetime with rate $$\lambda$$. Then for $$x \ge 0$$,
$$
F(x) = \Prob(X \le x) = p + (1-p)(1 - e^{-\lambda x}),
$$
which jumps by $$p$$ at $$0$$ and is continuous elsewhere. There is no density: the distribution has an atom at zero. Mixed variables arise whenever a measurement is censored or rounded, and they are why the distribution function, not the density, is the primary description.
::end

::warn{title="Common pitfall"}
"Continuous" in probability does not mean "the function $$\omega \mapsto X(\omega)$$ is continuous". It refers to the *distribution*: the absence of atoms, plus absolute continuity. A random variable on a continuous sample space can be discrete (take $$X = \indicator{A}$$), and a random variable on a discrete sample space cannot be continuous. Always classify by the distribution, not by the domain.
::end

::thm{title="Theorem 2.1.10 (Discrete, continuous and mixed exhaust the useful cases)"}
Every distribution function $$F$$ decomposes uniquely as
$$
F = \alpha F_d + (1-\alpha)F_c,
$$
where $$F_d$$ is a step function (pure point part), $$F_c$$ is continuous, and $$\alpha \in [0,1]$$ is the total mass of the atoms. If $$F_c$$ is absolutely continuous it has a density; otherwise it has a singular part.
::end

::proof{title="Proof sketch (Lebesgue decomposition)"}
Let $$S = \{x : \Prob(X = x) > 0\}$$, which is at most countable because the masses sum to at most one. Put $$\alpha = \sum_{x \in S}\Prob(X=x)$$ and define $$F_d(x) = \alpha^{-1}\sum_{y \in S, y \le x}\Prob(X = y)$$ when $$\alpha>0$$. Then $$F_c = (F - \alpha F_d)/(1-\alpha)$$ has no atoms. Lebesgue's decomposition theorem for measures then splits $$F_c$$ into an absolutely continuous part and a singular continuous part. Uniqueness follows because the atoms of a distribution function are exactly its discontinuities. $$\blacksquare$$
::end

# Why measurability is worth the trouble

Three payoffs justify the abstraction. First, expectations are integrals, and integrals are defined only for measurable functions (Topic 2.4). Second, limits of random variables — the entire content of Module 4 — must themselves be random variables, and that requires closure properties that only measurability supplies. Third, conditioning on a sigma-algebra (Topic 4.1) is defined through measurability; without it the modern theory of prediction has no foundation.

::prop{title="Proposition 2.1.11 (Closure under limits) — supplementary"}
If $$X_1, X_2, \dots$$ are random variables then $$\sup_n X_n$$, $$\inf_n X_n$$, $$\limsup_n X_n$$ and $$\liminf_n X_n$$ are random variables. If the limit exists pointwise it is a random variable.
::end

::proof{title="Proof sketch"}
$$\{\sup_n X_n \le x\} = \bigcap_n \{X_n \le x\} \in \mathcal{F}$$, so the supremum is measurable; the infimum follows by negating. Then $$\limsup_n X_n = \inf_m \sup_{n\ge m}X_n$$ is measurable as an iterated infimum of suprema, and similarly for $$\liminf$$. A pointwise limit equals its limsup. $$\blacksquare$$
::end

# Summary and key results

::key{title="Key results of this topic"}
- A random variable is a measurable function from $$\Omega$$ to $$\mathbb{R}$$; measurability may be checked on half-lines.
- Its distribution $$\Prob_X(B) = \Prob(X \in B)$$ is a probability measure on the Borel sets, and it alone determines every probability statement about $$X$$.
- Indicators and simple functions are random variables; Borel functions of random variables are random variables.
- Discrete, continuous, mixed (and singular) types are distinguished by the distribution, and every distribution splits into a discrete and a continuous part.
- Suprema, infima and limits of random variables are random variables.
::end

::exercise{title="Exercise 2.1.1" level="1"}
Let $$\Omega = \{1,2,3,4\}$$ with $$\Prob(\{i\}) = 1/4$$ and $$X(i) = i^{2}$$. Write down the distribution of $$X$$ and identify its type.
@@hint
List the values and their preimages.
@@answer
$$X$$ takes the values $$1,4,9,16$$ each with probability $$1/4$$. It is discrete; the atoms are those four points.
::end

::exercise{title="Exercise 2.1.2" level="2"}
Let $$U \sim \Unif(0,1)$$ and $$X = \lfloor 10U \rfloor$$. Find the distribution of $$X$$ and its type.
@@hint
$$\lfloor 10U\rfloor = k$$ iff $$k/10 \le U < (k+1)/10$$.
@@answer
$$\Prob(X = k) = 1/10$$ for $$k = 0,\dots,9$$, so $$X$$ is discrete uniform on $$\{0,\dots,9\}$$. A continuous variable has been discretised by a step function; the distribution is discrete even though the underlying variable is continuous.
::end

::exercise{title="Exercise 2.1.3" level="3"}
Let $$X$$ have distribution function $$F$$ and define $$Y = F(X)$$. Show that if $$F$$ is continuous then $$Y \sim \Unif(0,1)$$. What happens if $$F$$ has atoms?
@@hint
For $$y \in (0,1)$$, use $$\Prob(F(X) \le y)$$ and the quantile $$q_y = \inf\{x : F(x) \ge y\}$$.
@@answer
If $$F$$ is continuous and strictly increasing, $$F(X) \le y \iff X \le F^{-1}(y)$$, so $$\Prob(Y\le y) = F(F^{-1}(y)) = y$$, the uniform distribution function. With atoms the argument fails at the jumps: writing $$F^{-1}(y) = \inf\{x: F(x)\ge y\}$$ one gets only $$\Prob(Y \le y) \ge y$$ with equality except possibly on a countable set, and $$\Prob(Y \le F(a)) > \Prob(X \le a)$$ at atoms. In general $$Y$$ is stochastically larger than uniform, and $$Y$$ is uniform iff $$F$$ is continuous. The construction is the probability integral transform used for simulation.
::end

::ref{book="TB3" sec="Ch. 2, §2.1 (Random Variables) and §2.2 (Probability distribution of a random variable)"}
::ref{book="TB2" sec="Ch. 3, §1.1 (Random variables and their distributions)"}
