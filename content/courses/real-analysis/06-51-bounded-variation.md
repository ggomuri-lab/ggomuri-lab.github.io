---
chapter: Chapter 6. Complex Measures (Rudin)
title: 6.1 The Total Variation Is Finite
---
:::thm Lemma 6.3
If \(z_1,\dots,z_N\in\mathbb C\), there is \(S\subset\{1,2,\dots,N\}\) with

$$
\Big|\sum_{k\in S}z_k\Big|\ge\frac1\pi\sum_{k=1}^{N}|z_k|.
$$
:::

:::proof
Write \(z_k=|z_k|e^{i\alpha_k}\) and for \(-\pi\le\theta\le\pi\) let \(S(\theta)=\{k: \cos(\alpha_k-\theta)>0\}\). Then

$$
\Big|\sum_{S(\theta)}z_k\Big|=\Big|\sum_{S(\theta)}e^{-i\theta}z_k\Big|\ge\operatorname{Re}\sum_{S(\theta)}e^{-i\theta}z_k=\sum_{k=1}^{N}|z_k|\cos^+(\alpha_k-\theta).
$$

Choose \(\theta_0\) at which the last sum is maximal and put \(S=S(\theta_0)\). Since \(\int_{-\pi}^{\pi}\cos^+(\alpha-\theta)\,d\theta=2\) for every \(\alpha\), integrating over \(\theta\) gives

$$
2\pi\Big|\sum_{S}z_k\Big|\ge\sum_{k=1}^{N}|z_k|\int_{-\pi}^{\pi}\cos^+(\alpha_k-\theta)\,d\theta=2\sum_{k=1}^{N}|z_k|.\quad∎
$$
:::

:::thm 6.4
If \(\mu\) is a complex measure on \(X\), then \(|\mu|(X)<\infty\).
:::

:::proof Splitting a set of infinite variation
Suppose \(|\mu|(E)=\infty\) for some \(E\in\mathfrak M\). Put \(t=\pi(1+|\mu(E)|)\). Since \(|\mu|(E)>t\), there are a partition \(\{E_i\}\) of \(E\) and \(N\) with \(\sum_{i=1}^{N}|\mu(E_i)|>t\). By Lemma 6.3 with \(z_i=\mu(E_i)\), there is a set \(A\), a union of some of the \(E_i\), with

$$
|\mu(A)|>\frac t\pi\ge1.
$$

With \(B=E\setminus A\),

$$
|\mu(B)|=|\mu(E)-\mu(A)|\ge|\mu(A)|-|\mu(E)|>\frac t\pi-|\mu(E)|=1.
$$

So \(E\) splits into disjoint \(A,B\) with \(|\mu(A)|>1\), \(|\mu(B)|>1\). Since \(|\mu|\) is a measure, at least one of \(|\mu|(A)\), \(|\mu|(B)\) is infinite.
:::

:::proof Conclusion
If \(|\mu|(X)=\infty\), there are disjoint \(A_1,B_1\) with \(|\mu(A_1)|>1\), \(|\mu|(B_1)=\infty\). Splitting \(B_1\), we get \(A_2,B_2\subset B_1\) with \(|\mu(A_2)|>1\), \(|\mu|(B_2)=\infty\). Continuing, we get disjoint sets \(A_i\) with \(|\mu(A_i)|>1\). Then

$$
\mu\Big(\bigcup_iA_i\Big)=\sum_i\mu(A_i),
$$

but \(\mu(A_i)\) does not tend to \(0\), so the series cannot converge: a contradiction. ∎
:::

:::def Remark 6.5: the space of complex measures
For complex measures \(\mu,\lambda\) on \(\mathfrak M\) and a scalar \(c\), define

$$
(\mu+\lambda)(E)=\mu(E)+\lambda(E),\qquad(c\mu)(E)=c\,\mu(E).
$$

These are complex measures, so the complex measures on \(\mathfrak M\) form a vector space. With \(\|\mu\|=|\mu|(X)<\infty\) it becomes a normed linear space.
:::
