:::def Definition 13.4 (sets of oriented intervals)
\(\Phi\)를 \(\mathbb C\)의 **oriented** interval \([a,b]\) (방향이 주어진 segment)의 유한 모임이라 하자. 모든 \(p\in\mathbb C\)에 대해 다음이 성립하면 \(\Phi\)를 **balanced**라 한다.

\(\#\{\)\(p\)에서 끝나는 \(\Phi\)의 interval\(\}=\#\{\)\(p\)에서 시작하는 \(\Phi\)의 interval\(\}\).
:::

:::ex Example
rectangle \(a\to b\to c\to d\to a\)이면 \(\Phi=\{[a,b],[b,c],[c,d],[d,a]\}\). 어느 segment의 끝도 아닌 점 \(p\)에서는 양쪽이 \(0\)으로 같다.
:::

:::note Remark / Lemma
cycle(closed path들의 합)은 balanced다. 거꾸로 \(\Phi\) balanced이면 \(\Phi\)의 segment들의 합은 cycle이다.
:::

:::thm Theorem 13.5
\(K\)를 open set \(\Omega\subset\mathbb C\)의 compact subset이라 하자. 모든 \(f\in H(\Omega)\)와 \(z\in K\)에 대해 다음이 성립하는 \(\Omega\setminus K\) 안의 cycle \(\Gamma\)가 있다.

$$
f(z)=\frac{1}{2\pi i}\int_\Gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta .
$$
:::

:::proof grid 만들기
\(\eta=\tfrac12\operatorname{dist}(K,\partial\Omega)>0\) (\(K\) compact, \(\Omega\) open) \(\cdots(\ast)\)라 하자. 평면을 한 side의 length가 \(\eta\)인 square들로 나누고, \(K\)와 만나는 것을 \(Q_1,\dots,Q_m\)이라 하자 (\(K\)가 compact라 유한 개로 덮인다). 각 \(Q_j\)의 diagonal은 \(\sqrt2\,\eta<2\eta\)이므로 \((\ast)\)에 의해 모든 \(j\)에서 \(Q_j\subset\Omega\)이다. \(Q_j\)의 side에 positive orientation을 준다.
:::

:::proof 겹치는 side 지우기
\(\Sigma\)를 \(Q_1,\dots,Q_m\)의 모든 oriented edge의 모임, \(\Sigma_0=\{\gamma\in\Sigma:-\gamma\in\Sigma\}\)라 하자 (두 square가 공유해서 서로 지워지는 변). \(\Sigma\)와 \(\Sigma_0\)는 balanced이므로 \(\Phi=\Sigma\setminus\Sigma_0\)도 balanced이다.

모든 \(\gamma\in\Phi\)에 대해 \(\gamma^*\subset\Omega\setminus K\)이다: side가 \(K\)와 만나면 그 side의 양쪽 square가 모두 \(K\)와 만나므로 \(\Sigma_0\)에 들어간다. \(\Gamma\) = \(\Phi\)의 interval들의 합이라 하자. 그러면 \(\Gamma\)는 \(\Gamma^*\subset\Omega\setminus K\)인 cycle이고, chain으로서 \(\Gamma=\partial Q_1+\dots+\partial Q_m\)이다.
:::

:::fix 교정
노트는 \(\Sigma_0\)를 "\(\gamma^*\cap K=\emptyset\)인 변"과 같다고 적었다. 반대다: \(K\)와 만나는 side는 모두 \(\Sigma_0\)에 속한다(그래서 남은 side는 \(K\)를 피한다).
:::

:::proof winding number와 결론
\(\alpha\notin\bigcup\partial Q_j\)이면 \(\operatorname{Ind}_\Gamma(\alpha)=\sum_{j=1}^m\operatorname{Ind}_{\partial Q_j}(\alpha)\)이므로

$$
\operatorname{Ind}_\Gamma(\alpha)=\begin{cases}0, & \alpha\notin\Omega,\\ 1, & \alpha\in\bigcup_j\operatorname{Int}(Q_j).\end{cases}
$$

\(\alpha\in K\)이면 \(\alpha\notin\Gamma^*\)이고 \(\alpha\)는 어떤 \(\operatorname{Int}(Q_j)\)의 limit point므로 \(\operatorname{Ind}_\Gamma(\alpha)=1\)이다. 따라서 \(K\)에서 \(\operatorname{Ind}_\Gamma=1\), \(\Omega\) 밖에서 \(0\)이다. Cauchy's theorem (10.35)을 적용하면

$$
f(z)=\frac{1}{2\pi i}\int_\Gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta\qquad\forall z\in K.\quad∎
$$
:::
