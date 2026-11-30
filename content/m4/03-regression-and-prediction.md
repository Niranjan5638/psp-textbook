---
title: Regression and Prediction
order: 3
slug: regression-and-prediction
minutes: 50
kind: Theory
blurb: Optimal predictors in mean square, regression functions, linear regression as projection and the meaning of R-squared.
objectives: Define the regression function and prove it is the mean-square optimal predictor. || Derive the best linear predictor and relate it to correlation. || Interpret residual variance and R-squared. || Distinguish the regression function from a linear approximation.
prereqs: Topics 4.1–4.2; Topic 3.7.
---

# What "best prediction" means

Suppose we observe $$X$$ and must guess $$Y$$. The guess is a function $$g(X)$$, and the error is $$Y - g(X)$$. Different loss functions give different optimal guesses:

- squared error: minimise $$\E[(Y-g(X))^{2}]$$ — the answer is the conditional mean;
- absolute error: minimise $$\E|Y-g(X)|$$ — the answer is the conditional median;
- zero-one error (classification): the answer is the conditional mode.

This topic develops the squared-error case, which is the one that leads to regression.

::thm{title="Theorem 4.3.1 (Regression function is the optimal predictor)"}
For square-integrable $$Y$$ and any $$X$$, the function minimising $$\E[(Y-g(X))^{2}]$$ over all measurable $$g$$ is the **regression function**
$$
m(X) = \E[Y\given X],
$$
and the minimum mean squared error is $$\E[\Var(Y\given X)]$$.
::end

::proof{title="Proof"}
This is Theorem 4.1.6 with $$\mathcal{G} = \sigma(X)$$: the $$\sigma(X)$$-measurable variables are exactly the functions of $$X$$, so the projection of $$Y$$ onto them is $$\E[Y\given X]$$. The minimum value is $$\E[(Y-\E[Y\given X])^{2}] = \E[\Var(Y\given X)]$$ by the total variance formula. $$\blacksquare$$
::end

::ex{level="2" title="Example 4.3.2 (Regression function that is not linear)"}
Let $$X\sim\Unif(-1,1)$$ and $$Y = X^{2} + \varepsilon$$ with $$\varepsilon\sim\normal(0,\sigma^{2})$$ independent of $$X$$. Then
$$
\E[Y\given X] = X^{2},
$$
which is quadratic. The best linear predictor is different: since $$\Cov(X,Y) = \E[X^{3}] = 0$$ and $$\E Y = \E[X^{2}] = 1/3$$, the best line is the constant $$1/3$$, with mean squared error $$\E[(X^{2}-1/3)^{2}] + \sigma^{2} = \frac{4}{45}+\sigma^{2}$$. Using a linear model here would discard all the information in $$X$$ — the classic illustration that zero correlation does not mean no predictive value.
::end

# Best linear predictor

::thm{title="Theorem 4.3.3 (Best linear predictor)"}
Among predictors of the form $$a + bX$$, the mean squared error is minimised by
$$
b^{*} = \frac{\Cov(X,Y)}{\Var(X)} = \rho\frac{\sigma_Y}{\sigma_X},\qquad a^{*} = \E Y - b^{*}\E X,
$$
and the minimum is $$\sigma_Y^{2}(1-\rho^{2})$$.
::end

::proof{title="Proof"}
Minimise $$\phi(a,b) = \E[(Y - a - bX)^{2}]$$. Differentiating,
$$
\frac{\partial\phi}{\partial a} = -2\E[Y-a-bX],\qquad \frac{\partial\phi}{\partial b} = -2\E[X(Y-a-bX)].
$$
Setting both to zero gives $$a = \E Y - b\E X$$ and $$\E[XY] - a\E X - b\E[X^{2}] = 0$$. Substituting $$a$$ and using $$\E[XY]-\E X\E Y = \Cov(X,Y)$$, $$\E[X^{2}]-(\E X)^{2} = \Var X$$ gives $$b^{*} = \Cov(X,Y)/\Var X$$. The second derivative matrix is positive definite (it is $$2$$ times the covariance matrix of $$(1,X)$$), so the stationary point is the minimum. Substituting,
$$
\E[(Y-a^{*}-b^{*}X)^{2}] = \sigma_Y^{2} - 2b^{*}\Cov(X,Y) + (b^{*})^{2}\sigma_X^{2} = \sigma_Y^{2}\big(1-\rho^{2}\big). \qquad \blacksquare
$$
::end

::ex{level="2" title="Example 4.3.4 (Fitting a line to two variables)"}
Let $$\E X = 2$$, $$\E Y = 5$$, $$\sigma_X = 1.5$$, $$\sigma_Y = 4$$, $$\rho = 0.6$$. Then
$$
b^{*} = 0.6\cdot\frac{4}{1.5} = 1.6,\qquad a^{*} = 5 - 1.6(2) = 1.8,
$$
so the fitted line is $$\hat y = 1.8 + 1.6x$$. The residual variance is $$16(1-0.36) = 10.24$$, i.e. residual standard deviation $$3.2$$, against $$4$$ for predicting by the mean alone. The proportional reduction $$1-10.24/16 = 0.36 = \rho^{2}$$ is the population $$R^{2}$$.
::end

::remark{title="Regression to the mean, quantified"}
The slope $$b^{*} = \rho\sigma_Y/\sigma_X$$ satisfies $$|b^{*}| < \sigma_Y/\sigma_X$$ whenever $$|\rho|<1$$. In standardised units the slope is exactly $$\rho$$, which is less than one: a predictor one standard deviation above the mean is expected to be only $$\rho$$ standard deviations above the mean in the response. This is regression to the mean, and it is a property of the joint distribution, not a defect of the method.
::end

::thm{title="Theorem 4.3.5 (When linear is optimal)"}
The best linear predictor coincides with the regression function $$\E[Y\given X]$$ for all joint laws in which the regression function is linear; this holds in particular when $$(X,Y)$$ is bivariate normal.
::end

::proof{title="Proof"}
If $$\E[Y\given X] = a + bX$$, then taking expectations gives $$a = \E Y - b\E X$$, and multiplying by $$X$$ and taking expectations gives $$\E[XY] = a\E X + b\E[X^{2}]$$, whence $$b = \Cov(X,Y)/\Var X$$. So the regression coefficients are exactly $$a^{*},b^{*}$$. For the bivariate normal, Theorem 3.7.8 shows the regression function is linear with those coefficients. $$\blacksquare$$
::end

::warn{title="Common pitfall"}
A high $$R^{2}$$ does not mean the model is correct, and a low $$R^{2}$$ does not mean $$X$$ is uninformative: Example 4.3.2 has $$R^{2} = 0$$ with perfect nonlinear predictability. Conversely, a large slope does not imply a large correlation — the slope depends on the units. Report both, and always plot.
::end

::exercise{title="Exercise 4.3.1" level="1"}
$$\E X = 0$$, $$\Var X = 4$$, $$\E Y = 1$$, $$\Var Y = 9$$, $$\Cov(X,Y) = -3$$. Find the best linear predictor and the residual variance.
@@hint
$$b^{*} = -3/4$$.
@@answer
$$b^{*} = -0.75$$, $$a^{*} = 1$$; prediction $$\hat y = 1 - 0.75x$$; residual variance $$9(1-\rho^{2})$$ with $$\rho = -3/6 = -0.5$$, so $$9(1-0.25) = 6.75$$.
::end

::exercise{title="Exercise 4.3.2" level="2"}
Show that the best linear predictor of $$Y$$ given $$X$$ has the same correlation with $$Y$$ as $$X$$ does, in the sense that $$\Corr(\hat Y, Y) = |\rho|$$.
@@hint
$$\Cov(\hat Y, Y) = b^{*}\Cov(X,Y)$$.
@@answer
$$\hat Y = \E Y + b^{*}(X-\E X)$$, so $$\Var\hat Y = (b^{*})^{2}\sigma_X^{2} = \rho^{2}\sigma_Y^{2}$$ and $$\Cov(\hat Y,Y) = b^{*}\Cov(X,Y) = \rho^{2}\sigma_Y^{2}$$. Hence $$\Corr(\hat Y,Y) = \rho^{2}\sigma_Y^{2}/(|\rho|\sigma_Y\cdot\sigma_Y) = |\rho|$$.
::end

::exercise{title="Exercise 4.3.3" level="3"}
Let $$Y$$ be Bernoulli($$p$$) and $$X$$ a predictor with $$\Prob(Y=1\given X=x) = m(x)$$. Show that the optimal predictor under squared error is $$m(X)$$, and that under zero-one loss it is the indicator of $$\{m(X) > 1/2\}$$.
@@hint
For zero-one loss, minimise $$\Prob(\text{error}\given X=x)$$ pointwise.
@@answer
Squared error: Theorem 4.3.1 gives $$\E[Y\given X] = m(X)$$. Zero-one: the conditional error probability given $$X=x$$ is $$1-m(x)$$ if we predict 1 and $$m(x)$$ if we predict 0; choosing the smaller gives prediction 1 iff $$m(x)>1/2$$. Note the two answers differ: the conditional mean is not a classification rule, and thresholding it at $$1/2$$ is optimal only for symmetric zero-one loss.
::end

::ref{book="TB3" sec="Ch. 4, §4.5 (Conditional Expectation as best predictor)"}
::ref{book="TB2" sec="Ch. 10, §1 (Covariance analysis and linear regression)"}
