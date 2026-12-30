---
chapter: Chapter 5. Descriptive Statistics
title: 5.2 Skewness and Kurtosis
---
Variance tells how spread out the data are, but not the shape: asymmetry and peakedness.

:::def Skewness and excess kurtosis
$$
S(X)=\frac1n\sum_{i=1}^{n}\frac{(X_i-\bar X)^3}{\sigma^3},\qquad K(X)=\frac1n\sum_{i=1}^{n}\frac{(X_i-\bar X)^4}{\sigma^4}-3 .
$$

\(S=0\) for a symmetric distribution; \(S>0\) means a longer right tail, \(S<0\) a longer left tail. The \(3\) is subtracted because \(\mathbb E[Z^4]=3\) for \(Z\sim N(0,1)\). \(K>0\) means a sharper peak and heavier tails than the normal distribution, \(K<0\) a flatter shape.
:::

:::fix 교정
노트는 왜도가 음수이면 "왼쪽으로 치우친 분포"라고 적었다. 음의 왜도는 **꼬리**가 왼쪽에 길고 자료는 오른쪽에 몰려 있다는 뜻이다.
:::
