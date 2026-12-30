t-test는 population variance를 모를 때, z-test는 알 때 mean을 비교한다.

| | t-test | z-test | ANOVA |
|---|---|---|---|
| 집단의 수 | 2개 이하 | 2개 이하 | 3개 이상 |
| 모분산 | 모름 | 알고 있음 | 모름 |

**one sample** test는 mean을 주어진 값과, **two sample** test는 독립된 두 집단을, **paired** test는 같은 대상의 두 측정을 비교한다.

:::def Test statistics
population mean이 \(\mu\)라는 가설에 대해

$$
z=\frac{\bar X-\mu}{\sigma/\sqrt n},\qquad t=\frac{\bar X-\mu}{s/\sqrt n},
$$

\(t\)의 자유도는 \(n-1\)이다. mean의 confidence interval은

$$
\bar X\pm t_{\alpha/2,\,n-1}\,\frac{s}{\sqrt n}.
$$

양측검정은 \(|t|\le t_{\alpha/2,\,n-1}\)이면 \(H_0\)를 유지한다.
:::
