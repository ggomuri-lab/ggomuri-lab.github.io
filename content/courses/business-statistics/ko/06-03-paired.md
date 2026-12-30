paired test는 같은 대상을 두 번 측정할 때(예: 변경 전후) 쓴다.

:::def Paired statistic
\(D_i=X_i-Y_i\), \(\mu_D=\mu_X-\mu_Y\)라 하면

$$
\bar D=\frac1n\sum_{i=1}^{n}D_i,\qquad s_D=\sqrt{\frac{1}{n-1}\sum_{i=1}^{n}(D_i-\bar D)^2},\qquad t=\frac{\bar D-\mu_D}{s_D/\sqrt n},
$$

자유도는 \(n-1\)이다. confidence interval은 \(\bar D\pm t_{\alpha/2,\,n-1}\,s_D/\sqrt n\)이다.
:::

:::fix 교정
노트의 \(s_D\) 식은 분산(\(s_D^2\))이다. 표준편차는 제곱근을 취해야 한다.
:::

관측값은 쌍을 이루어야 한다. 두 측정의 independence나 등분산은 가정하지 않는다. 결측값은 먼저 처리해야 한다.

| 방법 | 설명 |
|---|---|
| 삭제법 | 해당 대상을 뺀다 |
| 표본 평균법 | sample mean으로 대체 |
| 단순 대치법 | regression 등으로 예측 |
| 다중 대치법 | 여러 후보값을 추정해 뽑는다 |
| Hot-deck | 비슷한 대상의 관측값을 가져온다 |
