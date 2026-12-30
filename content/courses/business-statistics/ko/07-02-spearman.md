:::def Spearman correlation
\(x\)의 순위 \(R_i\)와 \(y\)의 순위 \(S_i\)의 Pearson correlation이다. 동순위가 없으면

$$
\rho_s=1-\frac{6\sum_{i=1}^{n}(R_i-S_i)^2}{n(n^2-1)}\in[-1,1].
$$
:::

:::fix 교정
\(1-6\sum d^2/(n(n^2-1))\) 꼴은 동순위(tie)가 없을 때만 정확하다. 동순위가 있으면 순위의 Pearson 상관계수를 쓴다.
:::
