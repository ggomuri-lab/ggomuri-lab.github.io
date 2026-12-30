---
chapter: Chapter 6. t-Tests
title: 6.2 The Two Sample t-Test
---
:::def Equal variances
$$
t=\frac{(\bar X_1-\bar X_2)-(\mu_1-\mu_2)}{s_p\sqrt{1/n_1+1/n_2}},\qquad s_p^2=\frac{(n_1-1)s_1^2+(n_2-1)s_2^2}{n_1+n_2-2},
$$

with \(n_1+n_2-2\) degrees of freedom. \(s_p^2\) is the pooled variance.
:::

:::def Unequal variances (Welch)
$$
t=\frac{(\bar X_1-\bar X_2)-(\mu_1-\mu_2)}{\sqrt{s_1^2/n_1+s_2^2/n_2}},\qquad df=\frac{\big(s_1^2/n_1+s_2^2/n_2\big)^2}{\dfrac{(s_1^2/n_1)^2}{n_1-1}+\dfrac{(s_2^2/n_2)^2}{n_2-1}} .
$$
:::

:::fix 교정: Welch degrees of freedom
노트의 \(df\) 식은 분모의 \(s_i^2/n_i\)에 제곱이 빠져 있다.
:::
