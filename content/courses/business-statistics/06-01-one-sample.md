---
chapter: Chapter 6. t-Tests
title: 6.1 The One Sample t-Test
---
A t-test compares means when the population variance is unknown; a z-test when it is known.

| | t-test | z-test | ANOVA |
|---|---|---|---|
| number of groups | at most 2 | at most 2 | 3 or more |
| population variance | unknown | known | unknown |

The **one sample** test compares a mean with a given value, the **two sample** test compares two independent groups, and the **paired** test compares two measurements on the same subjects.

:::def Test statistics
For the hypothesis that the population mean is \(\mu\),

$$
z=\frac{\bar X-\mu}{\sigma/\sqrt n},\qquad t=\frac{\bar X-\mu}{s/\sqrt n},
$$

where \(t\) has \(n-1\) degrees of freedom. The confidence interval for the mean is

$$
\bar X\pm t_{\alpha/2,\,n-1}\,\frac{s}{\sqrt n}.
$$

The two sided test keeps \(H_0\) if \(|t|\le t_{\alpha/2,\,n-1}\).
:::
