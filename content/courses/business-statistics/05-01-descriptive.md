---
chapter: Chapter 5. Descriptive Statistics
title: 5.1 Mean, Variance and Standard Deviation
---
:::def Three means
The **arithmetic mean** is the sum of the data divided by their number:

$$
\bar X=\frac1n\sum_{i=1}^{n}X_i .
$$

The **geometric mean** is the \(n\)-th root of the product, used for quantities which combine by multiplication:

$$
G=\Big(\prod_{i=1}^{n}X_i\Big)^{1/n}.
$$

The **harmonic mean** is the reciprocal of the mean of the reciprocals, used for average rates:

$$
H=\Big(\frac1n\sum_{i=1}^{n}\frac{1}{X_i}\Big)^{-1}.
$$
:::

:::def Variance and standard deviation
The variance measures the spread of the data, which the mean does not show:

$$
\operatorname{Var}(X)=\frac1n\sum_{i=1}^{n}(X_i-\bar X)^2,\qquad\sigma(X)=\sqrt{\operatorname{Var}(X)} .
$$
:::

:::fix 교정
노트의 식은 \(n\)으로 나누는 모분산이다. 표본분산은 \(n-1\)로 나눈다.
:::
