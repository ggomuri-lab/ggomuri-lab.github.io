---
chapter: Chapter 6. Complex Measures (Rudin)
title: 6.4 The Hahn Decomposition and Functionals on L^p
---
:::note The Hahn decomposition
\(A\) carries all the positive mass of \(\mu\) and \(B\) all the negative mass: for \(E\in\mathfrak M\), \(E\subset A\) implies \(\mu(E)\ge0\), and \(E\subset B\) implies \(\mu(E)\le0\).
:::

:::thm Corollary: minimum property of the Jordan decomposition
If \(\mu=\lambda_1-\lambda_2\) with positive measures \(\lambda_1,\lambda_2\), then \(\lambda_1\ge\mu^+\) and \(\lambda_2\ge\mu^-\).
:::

:::proof 보충 풀이
Since \(\mu\le\lambda_1\),

$$
\mu^+(E)=\mu(E\cap A)\le\lambda_1(E\cap A)\le\lambda_1(E).
$$

In the same way \(-\mu\le\lambda_2\) gives \(\mu^-(E)\le\lambda_2(E)\). ∎
:::

:::fix 교정
노트는 \(E\subset B\)이면 \(\mu(E)<0\)이라고 적었다. \(\mu(E)=0\)일 수 있으므로 \(\le0\)이다.
:::

:::def 6.15 The functional given by g
Let \(\mu\) be a positive measure, \(1\le p\le\infty\) and \(\frac1p+\frac1q=1\). For \(g\in L^q(\mu)\) define

$$
\Phi_g(f)=\int_Xfg\,d\mu\qquad(f\in L^p(\mu)).
$$

By Hölder's inequality \(|\Phi_g(f)|\le\|f\|_p\,\|g\|_q\), so \(\Phi_g\) is a bounded linear functional on \(L^p(\mu)\) of norm at most \(\|g\|_q\).
:::

Do all bounded linear functionals on \(L^p(\mu)\) have this form, and is the representation unique? Yes for \(1\le p<\infty\) and \(\sigma\)-finite \(\mu\), but not for \(p=\infty\) in general (Exercise 6.13). Then \(g\mapsto\Phi_g\) is a one-to-one isometry of \(L^q\) onto \((L^p)^*\).
