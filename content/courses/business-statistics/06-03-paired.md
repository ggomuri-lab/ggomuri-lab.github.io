---
chapter: Chapter 6. t-Tests
title: 6.3 The Paired t-Test
---
The paired test is used when the same subjects are measured twice, for example before and after a change.

:::def Paired statistic
With \(D_i=X_i-Y_i\) and \(\mu_D=\mu_X-\mu_Y\),

$$
\bar D=\frac1n\sum_{i=1}^{n}D_i,\qquad s_D=\sqrt{\frac{1}{n-1}\sum_{i=1}^{n}(D_i-\bar D)^2},\qquad t=\frac{\bar D-\mu_D}{s_D/\sqrt n},
$$

with \(n-1\) degrees of freedom. The confidence interval is \(\bar D\pm t_{\alpha/2,\,n-1}\,s_D/\sqrt n\).
:::

:::fix 교정
노트의 \(s_D\) 식은 분산(\(s_D^2\))이다. 표준편차는 제곱근을 취해야 한다.
:::

The observations must come in pairs. Neither independence of the two measurements nor equal variances is assumed. Missing values have to be handled first:

| method | description |
|---|---|
| deletion | drop the subject |
| mean imputation | replace with the sample mean |
| single imputation | predict, for instance by regression |
| multiple imputation | draw several plausible values |
| hot deck | copy an observed value of a similar subject |
