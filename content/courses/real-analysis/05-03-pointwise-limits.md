---
chapter: Chapter 5. Examples of Banach Space Techniques
title: 5.2 Pointwise Limits of Bounded Operators
---
:::thm Corollary
Let \(X,Y\) be Banach spaces and \(\Lambda_n: X\to Y\) bounded linear operators such that \(\lim_{n\to\infty}\Lambda_nx\) exists for every \(x\in X\). Then these pointwise limits define a bounded linear operator \(\Lambda^*\).
:::

:::proof Linearity
For \(x,y\in X\) and scalars \(\alpha,\beta\), by the linearity of \(\Lambda_n\),

$$
\Lambda^*(\alpha x+\beta y)=\lim_{n\to\infty}\Lambda_n(\alpha x+\beta y)=\alpha\lim_{n\to\infty}\Lambda_nx+\beta\lim_{n\to\infty}\Lambda_ny=\alpha\Lambda^*x+\beta\Lambda^*y .
$$
:::

:::proof Boundedness
Let \(y_x=\lim\Lambda_nx\). Then \(\|\Lambda_nx\|\to\|y_x\|\). So there is \(N\) with \(\|\Lambda_nx\|<1+\|y_x\|\) for \(n\ge N\), and \(\|\Lambda_kx\|\le\|\Lambda_k\|\,\|x\|<\infty\) for \(k<N\). Hence \(\sup_n\|\Lambda_nx\|<\infty\) for each \(x\). By the uniform boundedness principle there is \(M\) with \(\sup_n\|\Lambda_n\|\le M\). Therefore

$$
\|\Lambda_nx\|\le M\|x\| .
$$

Letting \(n\to\infty\), by the continuity of the norm, \(\|\Lambda^*x\|\le M\|x\|\). So \(\|\Lambda^*\|\le M<\infty\). ∎
:::

:::fix 교정
노트는 \(\Lambda_nx\to y_x\)와 \(\|\Lambda_nx\|\to\|y_x\|\)를 동치로 적었는데 앞에서 뒤만 나온다. 증명에 필요한 것도 그 방향뿐이다.
:::
