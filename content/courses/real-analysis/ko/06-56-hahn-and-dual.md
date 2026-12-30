:::note The Hahn decomposition
\(A\)는 \(\mu\)의 양의 질량 전부를, \(B\)는 음의 질량 전부를 갖는다: \(E\in\mathfrak M\)에 대해 \(E\subset A\)이면 \(\mu(E)\ge0\), \(E\subset B\)이면 \(\mu(E)\le0\)이다.
:::

:::thm Corollary: minimum property of the Jordan decomposition
positive measure \(\lambda_1,\lambda_2\)에 대해 \(\mu=\lambda_1-\lambda_2\)이면 \(\lambda_1\ge\mu^+\), \(\lambda_2\ge\mu^-\)이다.
:::

:::proof 보충 풀이
\(\mu\le\lambda_1\)이므로

$$
\mu^+(E)=\mu(E\cap A)\le\lambda_1(E\cap A)\le\lambda_1(E).
$$

마찬가지로 \(-\mu\le\lambda_2\)에서 \(\mu^-(E)\le\lambda_2(E)\)를 얻는다. ∎
:::

:::fix 교정
노트는 \(E\subset B\)이면 \(\mu(E)<0\)이라고 적었다. \(\mu(E)=0\)일 수 있으므로 \(\le0\)이다.
:::

:::def 6.15 The functional given by g
\(\mu\)를 positive measure, \(1\le p\le\infty\), \(\frac1p+\frac1q=1\)이라 하자. \(g\in L^q(\mu)\)에 대해 다음을 정의한다.

$$
\Phi_g(f)=\int_Xfg\,d\mu\qquad(f\in L^p(\mu)).
$$

Hölder's inequality에 의해 \(|\Phi_g(f)|\le\|f\|_p\,\|g\|_q\)이므로 \(\Phi_g\)는 norm이 \(\|g\|_q\) 이하인 \(L^p(\mu)\)의 bounded linear functional이다.
:::

\(L^p(\mu)\)의 모든 bounded linear functional이 이 꼴이고 표현이 유일한가? \(1\le p<\infty\)이고 \(\mu\)가 \(\sigma\)-finite이면 그렇지만, \(p=\infty\)에서는 일반적으로 아니다(Exercise 6.13). 그러면 \(g\mapsto\Phi_g\)는 \(L^q\)에서 \((L^p)^*\) 위로의 one-to-one isometry이다.
