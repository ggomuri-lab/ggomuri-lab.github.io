spectrum은 eigenvalue의 집합이 하던 역할을 한다.

:::def Resolvent set and spectrum
\(T\in\mathcal L(E)\)라 하자. **resolvent set**은

$$
\rho(T)=\{\lambda\in\mathbb R: \ T-\lambda I\text{ is bijective from }E\text{ to }E\},
$$

**spectrum**은 \(\sigma(T)=\mathbb R\setminus\rho(T)\)이다. \(N(T-\lambda I)\ne\{0\}\)이면 real number \(\lambda\)는 **eigenvalue**이고, \(N(T-\lambda I)\)가 **eigenspace**이다. eigenvalue의 집합을 \(EV(T)\) (또는 point spectrum \(\sigma_p(T)\))라 한다.
:::

:::fix 교정
노트는 eigenvalue를 \(N(I-\lambda T)\ne\{0\}\)로 적었는데 \(N(T-\lambda I)\)이다.
:::

:::thm Proposition 6.7
bounded operator의 spectrum \(\sigma(T)\)는 compact이고 \(\sigma(T)\subset[-\|T\|,\|T\|]\)이다.
:::

:::proof 보충 풀이
\(|\lambda|>\|T\|\)이면 급수 \(\sum_{n\ge0}(T/\lambda)^n\)이 \(\mathcal L(E)\)에서 수렴하여 \(I-T/\lambda\)의 inverse를 주므로 \(\lambda\in\rho(T)\)이다. \(\rho(T)\)는 open이다: \(T-\lambda_0I\)가 bijective이면 \(T-\lambda I=(T-\lambda_0I)\big(I-(\lambda-\lambda_0)(T-\lambda_0I)^{-1}\big)\)이고, \(\lambda\)가 \(\lambda_0\)에 가까우면 같은 급수로 둘째 인수가 invertible이다. 따라서 \(\sigma(T)\)는 closed이고 bounded이다. ∎
:::

:::fix 교정
노트가 든 이유 "\(\|Tx\|\le\|T\|\) for \(\|x\|=1\)"은 eigenvalue가 \([-\|T\|,\|T\|]\)에 있다는 것만 보인다. spectrum 전체에는 위의 Neumann series가 필요하다.
:::

:::thm 6.8
\(T\in\mathcal K(E)\), \(\dim E=\infty\)라 하자. 그러면

1. (a) \(0\in\sigma(T)\),
2. (b) \(\sigma(T)\setminus\{0\}=EV(T)\setminus\{0\}\),
3. (c) 다음 중 하나가 성립한다: \(\sigma(T)=\{0\}\); 또는 \(\sigma(T)\setminus\{0\}\)이 finite set; 또는 \(\sigma(T)\setminus\{0\}\)이 \(0\)으로 수렴하는 sequence.
:::

:::proof (a)
\(0\notin\sigma(T)\)라 하자. 그러면 \(T\)는 bijective이고 open mapping theorem에 의해 \(T^{-1}\)는 bounded이다. compact operator와 bounded operator의 합성은 compact(Prop. 6.3)이므로 \(I=T\circ T^{-1}\)는 compact이다. 그러면 \(B_E\)가 compact이고 Theorem 6.5에 의해 \(\dim E<\infty\)가 되어 모순이다. ∎
:::

:::fix 교정
노트는 중간에 "\(T^{-1}\)가 compact"임을 보이려 했는데, 그 open cover 논증은 성립하지 않고 필요하지도 않다. \(T\)가 compact이고 \(T^{-1}\)가 bounded인 것으로 충분하다.
:::

:::proof (b)
\(\lambda\in\sigma(T)\setminus\{0\}\)이고 \(N(T-\lambda I)=\{0\}\)이라 하자. \(I-T/\lambda\)에 Fredholm alternative 6.6(c)를 적용하면 \(R(T-\lambda I)=E\)이다. 따라서 \(T-\lambda I\)는 bijective이고 \(\lambda\in\rho(T)\)가 되어 모순이다. 즉 compact operator의 spectrum의 \(0\)이 아닌 점은 모두 eigenvalue이다. ∎
:::

:::thm Lemma 6.2
\(T\in\mathcal K(E)\)이고 \(\lambda_n\in\sigma(T)\setminus\{0\}\) \((n\ge1)\)이 서로 다른 실수이며 \(\lambda_n\to\lambda\)이면 \(\lambda=0\)이다.
:::

:::proof Lemma 6.2: a strictly increasing chain
(b)에 의해 \(Te_n=\lambda_ne_n\)인 \(e_n\ne0\)이 있다. \(E_n=\operatorname{span}\{e_1,\dots,e_n\}\)이라 하자. \(e_n\)들은 linearly independent이다: \(n\)까지 성립하고 \(e_{n+1}=\sum_{i\le n}\alpha_ie_i\)라 하면

$$
Te_{n+1}=\sum_{i\le n}\alpha_i\lambda_ie_i=\sum_{i\le n}\alpha_i\lambda_{n+1}e_i,
$$

이므로 \(\sum\alpha_i(\lambda_i-\lambda_{n+1})e_i=0\), 따라서 모든 \(\alpha_i=0\)이 되어 \(e_{n+1}\ne0\)에 모순이다. 그러므로 \(E_n\subsetneq E_{n+1}\). 또 \((T-\lambda_nI)E_n\subset E_{n-1}\)이다.
:::

:::proof Lemma 6.2: conclusion
Riesz's lemma에 의해 \(\|u_n\|=1\), \(\operatorname{dist}(u_n,E_{n-1})\ge\frac12\)인 \(u_n\in E_n\)이 있다. \(2\le m<n\)이면 \(E_m\subset E_{n-1}\)이고

$$
\frac{Tu_n}{\lambda_n}-\frac{Tu_m}{\lambda_m}=u_n+\Big[\frac{(T-\lambda_nI)u_n}{\lambda_n}-\frac{(T-\lambda_mI)u_m}{\lambda_m}-u_m\Big].
$$

괄호 안은 \(E_{n-1}\)에 속하므로 norm은 \(\operatorname{dist}(u_n,E_{n-1})\ge\frac12\) 이상이다. \(\lambda\ne0\)이면 \(T\)가 compact이므로 \(Tu_n/\lambda_n\)이 convergent subsequence를 가져 이에 모순이다. 따라서 \(\lambda=0\). ∎
:::

:::fix 교정
노트는 "\(\lim\|Tu_n/\lambda_n-Tu_m/\lambda_m\|\)이 diverges"라고 적었다. 발산하는 것이 아니라 \(\frac12\) 이상으로 떨어져 있어 convergent subsequence가 없는 것이고, 그것이 compactness에 모순이다.
:::

:::proof (c)
\(n\ge1\)에 대해 \(\sigma(T)\cap\{|\lambda|\ge1/n\}\)은 compact이다. 이 집합은 finite이거나 공집합이다: 서로 다른 점이 무한히 많다면 Bolzano–Weierstrass에 의해 어떤 수열이 \(|\lambda|\ge1/n\)인 \(\lambda\)로 수렴하여 Lemma 6.2에 모순이다. 따라서 \(\sigma(T)\setminus\{0\}\)이 infinite이면 \(0\)으로 수렴하는 수열로 나열할 수 있다. ∎
:::

:::note
거칠게 말해 compact operator는 대각 성분이 \(0\)으로 가는 무한 대각행렬 \(\operatorname{diag}(1,\frac12,\frac14,\dots)\)처럼 생겼다. smoothing effect가 있어 복잡한 구조를 단순하게 만든다.
:::
