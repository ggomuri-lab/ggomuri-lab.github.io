---
chapter: Review Notes
title: Better Methods
---
:::ex Two groups: use Welch without a preliminary test
:::

:::proof Recommendation
Choosing the test after a test of equal variances changes the error rates of the whole procedure. Welch's test works well with equal or unequal variances, so it can be used from the start.
:::

:::ex The paired test is a one sample test
:::

:::proof One line
The paired test of \(x\) and \(y\) is the one sample test of \(D=x-y\) against \(0\). This also shows that the assumption is about \(D\), not about \(x\) and \(y\) separately.
:::

:::ex Partial correlation as a correlation of residuals
:::

:::proof Why the formula works
Standardize \(x,y,z\). The residuals are \(e_x=x-r_{xz}z\) and \(e_y=y-r_{yz}z\), and

$$
\operatorname{Cov}(e_x,e_y)=r_{xy}-r_{xz}r_{yz},\qquad\operatorname{Var}(e_x)=1-r_{xz}^2,\qquad\operatorname{Var}(e_y)=1-r_{yz}^2 .
$$

Dividing gives the partial correlation formula. ∎
:::
