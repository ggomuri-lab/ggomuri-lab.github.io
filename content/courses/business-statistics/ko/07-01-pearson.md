| 분석 | 변수 | 목적 |
|---|---|---|
| Pearson | 수치형 | 두 변수의 선형 관계 |
| Spearman | 순서형 또는 수치형 | 순위의 관계 |
| canonical | 두 변수 집단 | 집단 사이의 선형 관계 |

:::def Covariance and Pearson correlation
$$
s_{xy}=\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar x)(y_i-\bar y),\qquad r=\frac{s_{xy}}{s_xs_y}\in[-1,1].
$$

covariance는 선형 관계의 방향을, \(r\)는 강도까지 보여준다.
:::

:::def Partial correlation
제3의 변수 \(z\)가 \(x\)와 \(y\) 모두에 영향을 줄 수 있다. partial correlation은 \(x\)와 \(y\)에서 \(z\)의 선형 효과를 제거하고 남은 부분의 상관계수이다.

$$
r_{xy\cdot z}=\frac{r_{xy}-r_{xz}\,r_{yz}}{\sqrt{(1-r_{xz}^2)(1-r_{yz}^2)}} .
$$
:::
