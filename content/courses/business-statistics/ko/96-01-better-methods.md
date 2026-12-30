:::ex 두 집단: 사전 검정 없이 Welch
:::

:::proof Recommendation
등분산 검정 결과를 보고 검정을 고르면 전체 절차의 오류율이 달라진다. Welch 검정은 분산이 같든 다르든 잘 작동하므로 처음부터 쓰면 된다.
:::

:::ex paired test는 one sample test이다
:::

:::proof One line
\(x\), \(y\)의 paired test는 \(D=x-y\)를 \(0\)과 비교하는 one sample test이다. 가정이 \(x\), \(y\) 각각이 아니라 \(D\)에 대한 것임도 여기서 보인다.
:::

:::ex residual의 상관으로 본 partial correlation
:::

:::proof Why the formula works
\(x,y,z\)를 표준화한다. residual은 \(e_x=x-r_{xz}z\), \(e_y=y-r_{yz}z\)이고

$$
\operatorname{Cov}(e_x,e_y)=r_{xy}-r_{xz}r_{yz},\qquad\operatorname{Var}(e_x)=1-r_{xz}^2,\qquad\operatorname{Var}(e_y)=1-r_{yz}^2 .
$$

나누면 partial correlation 공식이 된다. ∎
:::
