\(W_t\)를 \(\mathbb P\)-Brownian motion, \(\mathbb E=\mathbb E^{\mathbb P}\)를 \(\mathbb P\)에 대한 expectation이라 하자. 상수 \(\theta\)에 대해 \(X_t=W_t+\theta t\)라 하자. \(X_t\)가 Brownian motion이 되는 probability measure \(\mathbb Q\)를 찾는다.

:::def Absolute continuity
\(\mu,\nu\)를 \((X,\mathcal M)\) 위의 measure라 하자. \(\mu(E)=0\)이면 \(\nu(E)=0\)일 때 \(\nu\)는 \(\mu\)에 대해 **absolutely continuous** \((\nu\ll\mu)\)이다. \(\nu\ll\mu\)이고 \(\mu\ll\nu\)이면 \(\mu\)와 \(\nu\)는 **equivalent**이다.
:::

:::thm Lévy's characterization of Brownian motion
\(X(t)=(X_1(t),\dots,X_n(t))\), \(X(0)=0\)를 \((\Omega,\mathcal F,\mathbb P)\) 위의 \(\mathbb R^n\)값 continuous process라 하자. 다음은 동치이다.

1. \(X\)는 \(\mathbb P\)에서 Brownian motion이다: 그 law가 \(n\)-dimensional Brownian motion의 law와 같다.
2. \(X\)는 \(\mathbb P\)에서 martingale이고, 모든 \(i,j\)에 대해 \(X_i(t)X_j(t)-\delta_{ij}t\)가 \(\mathbb P\)에서 martingale이다.
:::

:::fix 교정
노트의 정리에는 \(X(0)=0\)이 빠져 있다.
:::

:::note Method
\(\mathbb Q\)가 filtration \(\{\mathcal F_t\}\)에 대해 well defined임을 보이고, \(X_t\)와 \(X_t^2-t\)가 \(\mathbb Q\)-martingale임을 보인다. 그러면 Lévy 정리에 의해 \(X_t\)는 \(\mathbb Q\)에서 Brownian motion이다.
:::
