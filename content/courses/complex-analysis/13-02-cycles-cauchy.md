---
chapter: Chapter 13. Approximations by Rational Functions
title: 13.2 Oriented Intervals and Cauchy's Formula for Compact Sets
---
:::def Definition 13.4 (sets of oriented intervals)
Let \(\Phi\) be a finite collection of **oriented** intervals \([a,b]\) in \(\mathbb C\) (방향이 주어진 segment). \(\Phi\) is **balanced** iff for every \(p\in\mathbb C\),

\(\#\{\)intervals in \(\Phi\) ending at \(p\}=\#\{\)intervals in \(\Phi\) starting at \(p\}\).
:::

:::ex Example
rectangle \(a\to b\to c\to d\to a\)이면 \(\Phi=\{[a,b],[b,c],[c,d],[d,a]\}\). 어느 segment의 끝도 아닌 점 \(p\)에서는 양쪽이 \(0\)으로 같다.
:::

:::note Remark / Lemma
cycle(closed path들의 합)은 balanced다. 거꾸로 \(\Phi\) balanced이면 \(\Phi\)의 segment들의 합은 cycle이다.
:::

:::thm Theorem 13.5
Let \(K\) be a compact subset of an open set \(\Omega\subset\mathbb C\). There is a cycle \(\Gamma\) in \(\Omega\setminus K\) such that for all \(f\in H(\Omega)\) and \(z\in K\),

$$
f(z)=\frac{1}{2\pi i}\int_\Gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta .
$$
:::

:::proof grid 만들기
Let \(\eta=\tfrac12\operatorname{dist}(K,\partial\Omega)>0\) (\(K\) compact, \(\Omega\) open) \(\cdots(\ast)\). Subdivide the plane by squares with side length \(\eta\), and let \(Q_1,\dots,Q_m\) be the squares intersecting \(K\) (\(K\)가 compact라 유한 개로 덮인다). Each \(Q_j\) has diagonal \(\sqrt2\,\eta<2\eta\), so by \((\ast)\), \(Q_j\subset\Omega\) for all \(j\). Give the edges of \(Q_j\) the positive orientation.
:::

:::proof 겹치는 side 지우기
Let \(\Sigma\) be the collection of all oriented edges of \(Q_1,\dots,Q_m\), and \(\Sigma_0=\{\gamma\in\Sigma:-\gamma\in\Sigma\}\) (두 square가 공유해서 서로 지워지는 변). \(\Sigma\) and \(\Sigma_0\) are balanced, so \(\Phi=\Sigma\setminus\Sigma_0\) is balanced.

For every \(\gamma\in\Phi\), \(\gamma^*\subset\Omega\setminus K\): side가 \(K\)와 만나면 그 side의 양쪽 square가 모두 \(K\)와 만나므로 \(\Sigma_0\)에 들어간다. Let \(\Gamma\) = the sum of the intervals in \(\Phi\). Then \(\Gamma\) is a cycle with \(\Gamma^*\subset\Omega\setminus K\), and \(\Gamma=\partial Q_1+\dots+\partial Q_m\) as chains.
:::

:::fix 교정
노트는 \(\Sigma_0\)를 "\(\gamma^*\cap K=\emptyset\)인 변"과 같다고 적었다. 반대다: \(K\)와 만나는 side는 모두 \(\Sigma_0\)에 속한다(그래서 남은 side는 \(K\)를 피한다).
:::

:::proof winding number와 결론
For \(\alpha\notin\bigcup\partial Q_j\), \(\operatorname{Ind}_\Gamma(\alpha)=\sum_{j=1}^m\operatorname{Ind}_{\partial Q_j}(\alpha)\), so

$$
\operatorname{Ind}_\Gamma(\alpha)=\begin{cases}0, & \alpha\notin\Omega,\\ 1, & \alpha\in\bigcup_j\operatorname{Int}(Q_j).\end{cases}
$$

If \(\alpha\in K\), then \(\alpha\notin\Gamma^*\) and \(\alpha\) is a limit point of some \(\operatorname{Int}(Q_j)\), so \(\operatorname{Ind}_\Gamma(\alpha)=1\). Hence \(\operatorname{Ind}_\Gamma=1\) on \(K\) and \(0\) off \(\Omega\). Apply Cauchy's theorem (10.35):

$$
f(z)=\frac{1}{2\pi i}\int_\Gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta\qquad\forall z\in K.\quad∎
$$
:::
