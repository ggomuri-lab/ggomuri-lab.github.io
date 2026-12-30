---
chapter: Chapter 7. Correlation Analysis
title: 7.1 Pearson and Partial Correlation
---
| analysis | variables | purpose |
|---|---|---|
| Pearson | numeric | linear association of two variables |
| Spearman | ordinal or numeric | association of ranks |
| canonical | two sets of variables | linear association between the sets |

:::def Covariance and Pearson correlation
$$
s_{xy}=\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar x)(y_i-\bar y),\qquad r=\frac{s_{xy}}{s_xs_y}\in[-1,1].
$$

The covariance shows the direction of a linear relation; \(r\) also shows its strength.
:::

:::def Partial correlation
A third variable \(z\) may drive both \(x\) and \(y\). The partial correlation is the correlation of what is left of \(x\) and \(y\) after removing the linear effect of \(z\):

$$
r_{xy\cdot z}=\frac{r_{xy}-r_{xz}\,r_{yz}}{\sqrt{(1-r_{xz}^2)(1-r_{yz}^2)}} .
$$
:::
