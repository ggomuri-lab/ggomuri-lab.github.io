:::thm Corollary
\(X,Y\)를 Banach space, \(\Lambda_n: X\to Y\)를 bounded linear operator라 하고 모든 \(x\in X\)에서 \(\lim_{n\to\infty}\Lambda_nx\)가 존재한다고 하자. 그러면 이 pointwise limit은 bounded linear operator \(\Lambda^*\)를 정의한다.
:::

:::proof Linearity
\(x,y\in X\)와 scalar \(\alpha,\beta\)에 대해 \(\Lambda_n\)의 linearity에 의해

$$
\Lambda^*(\alpha x+\beta y)=\lim_{n\to\infty}\Lambda_n(\alpha x+\beta y)=\alpha\lim_{n\to\infty}\Lambda_nx+\beta\lim_{n\to\infty}\Lambda_ny=\alpha\Lambda^*x+\beta\Lambda^*y .
$$
:::

:::proof Boundedness
\(y_x=\lim\Lambda_nx\)라 하자. 그러면 \(\|\Lambda_nx\|\to\|y_x\|\)이다. 따라서 \(n\ge N\)에서 \(\|\Lambda_nx\|<1+\|y_x\|\)인 \(N\)이 있고, \(k<N\)에서 \(\|\Lambda_kx\|\le\|\Lambda_k\|\,\|x\|<\infty\)이다. 그러므로 각 \(x\)에서 \(\sup_n\|\Lambda_nx\|<\infty\)이다. uniform boundedness principle에 의해 \(\sup_n\|\Lambda_n\|\le M\)인 \(M\)이 있다. 따라서

$$
\|\Lambda_nx\|\le M\|x\| .
$$

\(n\to\infty\)로 하면 norm의 continuity에 의해 \(\|\Lambda^*x\|\le M\|x\|\)이다. 즉 \(\|\Lambda^*\|\le M<\infty\). ∎
:::

:::fix 교정
노트는 \(\Lambda_nx\to y_x\)와 \(\|\Lambda_nx\|\to\|y_x\|\)를 동치로 적었는데 앞에서 뒤만 나온다. 증명에 필요한 것도 그 방향뿐이다.
:::
