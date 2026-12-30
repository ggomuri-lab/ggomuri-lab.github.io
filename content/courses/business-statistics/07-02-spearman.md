---
chapter: Chapter 7. Correlation Analysis
title: 7.2 Spearman Rank Correlation
---
:::def Spearman correlation
It is the Pearson correlation of the ranks \(R_i\) of \(x\) and \(S_i\) of \(y\). Without ties,

$$
\rho_s=1-\frac{6\sum_{i=1}^{n}(R_i-S_i)^2}{n(n^2-1)}\in[-1,1].
$$
:::

:::fix 교정
\(1-6\sum d^2/(n(n^2-1))\) 꼴은 동순위(tie)가 없을 때만 정확하다. 동순위가 있으면 순위의 Pearson 상관계수를 쓴다.
:::
