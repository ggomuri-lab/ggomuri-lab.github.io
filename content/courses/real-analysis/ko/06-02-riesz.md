:::thm Lemma 6.1 Riesz's lemma
\(E\)를 normed space, \(M\)을 proper closed subspace \((M\ne E)\)라 하자. 모든 \(\varepsilon\in(0,1)\)에 대해 다음을 만족하는 \(u\in E\)가 있다.

$$
\|u\|=1\qquad\text{and}\qquad\operatorname{dist}(u,M)=\inf_{m\in M}\|u-m\|\ge1-\varepsilon .
$$
:::

:::proof
\(v\notin M\)을 택한다. \(M\)이 closed이므로 \(d:=\operatorname{dist}(v,M)>0\)이다(집합 \(A\)에 대해 \(\operatorname{dist}(x,A)=0\)일 필요충분조건은 \(x\in\bar A\)). 다음을 만족하는 \(m_0\in M\)을 택하고

$$
d\le\|v-m_0\|\le\frac{d}{1-\varepsilon}\qquad(*)
$$

\(u=(v-m_0)/\|v-m_0\|\)로 둔다. 모든 \(m\in M\)에 대해 \(m_0+\|v-m_0\|\,m\in M\)이므로

$$
\|u-m\|=\frac{\big\|v-(m_0+\|v-m_0\|\,m)\big\|}{\|v-m_0\|}\ge\frac{d}{\|v-m_0\|}\ge1-\varepsilon.\quad∎
$$
:::

:::thm 6.5 Riesz
normed space \(E\)의 closed unit ball \(B_E\)가 compact이면 \(E\)는 finite dimensional이다.
:::

:::proof
\(E\)가 infinite dimensional이라 하자. \(E_{n-1}\subset E_n\), \(E_{n-1}\ne E_n\)인 finite dimensional subspace \(E_n\)들이 있다. 각 \(E_{n-1}\)은 closed이므로 Lemma 6.1에 의해 다음을 만족하는 \(u_n\in E_n\)이 있다.

$$
\|u_n\|=1,\qquad\operatorname{dist}(u_n,E_{n-1})\ge\tfrac12\qquad(n=2,3,\dots).
$$

특히 \(m<n\)이면 \(\|u_n-u_m\|\ge\frac12\)이다. 따라서 \(\{u_n\}\subset B_E\)는 convergent subsequence를 갖지 않아 compactness에 모순이다. ∎
:::

:::fix 교정
노트는 "metric space에서 compact ⇔ 모든 bounded sequence가 convergent subsequence를 갖는다"고 적었다. 바른 말은 "compact ⇔ **그 집합 안의** 모든 sequence가 그 집합의 점으로 수렴하는 subsequence를 갖는다"이다. bounded 수열 조건은 \(\mathbb R^n\)에서의 이야기이며, 바로 이 정리가 무한 차원에서는 틀림을 보여 준다.
:::
