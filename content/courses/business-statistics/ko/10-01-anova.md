| 척도 | 의미 | 예 |
|---|---|---|
| nominal | 구분만 한다 | 성별, 지역 |
| ordinal | 순서가 있다 | 점유율 순위 |
| interval | 간격이 같다 | 만족도 점수 |
| ratio | 절대 영점이 있다 | 구매액, 방문 횟수 |

**ANOVA**는 nominal 변수로 나눈 셋 이상의 집단에서 interval 또는 ratio 변수의 mean 차이를 검정한다.

핵심은 **집단 간** variance를 **집단 내** variance와 비교하는 것이다. 각 집단의 퍼짐에 비해 집단이 멀리 떨어져 있으면 mean이 다르고, 분포가 많이 겹치면 다르지 않을 수 있다.

| 종류 | 목적 |
|---|---|
| one-way ANOVA | 요인 하나 |
| two-way ANOVA | 요인 둘 |
| MANOVA | 종속변수 둘 이상 |
| ANCOVA | covariate의 효과를 제거한 집단 차이 |

:::def Post-hoc comparisons
ANOVA가 동일하다는 가설을 기각한 뒤, post-hoc test로 어느 쌍이 다른지 찾는다.

1. **Fisher's LSD**: 등분산 가정. 유의한 \(F\) 뒤에 쓰며 표본 크기가 달라도 된다.
2. **Tukey's HSD**: 모든 쌍에 대한 오류를 통제하므로 LSD보다 엄격하다(크기가 다르면 Tukey–Kramer).
3. **Scheffé**: 보수적이며, 크기가 달라도 되고 일반적인 contrast에 쓴다.
4. **Duncan**: 등분산과 같은 표본 크기 가정. 집단을 가장 잘 분리하지만 type I error 위험이 크다.
:::

:::def Errors of a test
| | H0 유지 | H0 기각 |
|---|---|---|
| H0 참 | 옳은 결정 \((1-\alpha)\) | type I error \((\alpha)\) |
| H0 거짓 | type II error \((\beta)\) | 옳은 결정 \((1-\beta)\) |
:::

:::thm The F statistic
크기 \(n_j\), 집단 평균 \(\bar X_j\)인 \(k\)개 집단, 전체 평균 \(\bar X\), \(n=\sum n_j\)에 대해

$$
F=\frac{\sum_{j}n_j(\bar X_j-\bar X)^2/(k-1)}{\sum_{j}\sum_{i}(X_{ij}-\bar X_j)^2/(n-k)} .
$$

집단 간 variance가 집단 내 variance의 몇 배인지를 나타낸다.
:::

:::note
노트는 "\(F\)검정 통계량" 제목에서 끝난다. 위 식은 덧붙인 것이며, 분석 내용은 노트에 없다.
:::
