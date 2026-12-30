---
chapter: Chapter 7. Correlation Analysis
title: 7.3 Canonical Correlation Analysis
---
Canonical correlation analysis (CCA) studies the linear relation between two sets of variables \(x\in\mathbb R^p\) and \(y\in\mathbb R^q\).

:::def Canonical variates
The linear combinations \(U=\alpha^Tx\), \(V=\beta^Ty\) are **canonical variates**, \(\alpha,\beta\) are the **canonical coefficients**, and

$$
\rho=\max_{\alpha,\beta}\operatorname{Corr}(\alpha^Tx,\ \beta^Ty)
$$

is the first **canonical correlation**. The second pair maximizes the correlation among combinations uncorrelated with the first pair, and so on.

A **loading** is the correlation of a variate with a variable of its own set; a **cross loading** with a variable of the other set.
:::

Because \(\alpha,\beta\) are chosen to make the correlation as large as possible, the ordinary test of a Pearson correlation overstates its significance. Use a test made for canonical correlations, such as Wilks' lambda.

:::fix 교정
둘째 정준변수 쌍의 조건은 "linearly independent"가 아니라 첫째 쌍과 **uncorrelated**이다. 노트의 "제1 정준계수(first canonical variate pair)"는 제1 정준변수 쌍이다.
:::
