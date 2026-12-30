canonical correlation analysis (CCA)는 두 변수 집단 \(x\in\mathbb R^p\), \(y\in\mathbb R^q\) 사이의 선형 관계를 조사한다.

:::def Canonical variates
linear combination \(U=\alpha^Tx\), \(V=\beta^Ty\)가 **canonical variate**, \(\alpha,\beta\)가 **canonical coefficient**이고

$$
\rho=\max_{\alpha,\beta}\operatorname{Corr}(\alpha^Tx,\ \beta^Ty)
$$

가 첫째 **canonical correlation**이다. 둘째 쌍은 첫째 쌍과 uncorrelated인 결합 중에서 상관을 최대로 하는 것이며, 같은 방식으로 이어진다.

**loading**은 variate와 자기 집단 변수의 상관, **cross loading**은 상대 집단 변수와의 상관이다.
:::

\(\alpha,\beta\)는 상관이 가장 커지도록 고른 것이므로, 보통의 Pearson 상관 검정은 유의성을 과장한다. Wilks' lambda처럼 canonical correlation을 위한 검정을 써야 한다.

:::fix 교정
둘째 정준변수 쌍의 조건은 "linearly independent"가 아니라 첫째 쌍과 **uncorrelated**이다. 노트의 "제1 정준계수(first canonical variate pair)"는 제1 정준변수 쌍이다.
:::
