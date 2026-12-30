---
chapter: Chapter 14. Conformal Mapping
title: 14.2 Normal Families, Montel and Hurwitz
---
:::def Definition 14.5 (normal family)
Let \(\mathcal F\subset H(\Omega)\), \(\Omega\) a region. \(\mathcal F\) is **normal** iff every sequence in \(\mathcal F\) contains a subsequence which converges u.o.c.s. of \(\Omega\).
:::

:::note Remark
The limit function is not required to belong to \(\mathcal F\).
:::

:::thm Theorem 14.6 (Montel)
Let \(\mathcal F\subset H(\Omega)\) be uniformly bounded on each compact subset of \(\Omega\). Then \(\mathcal F\) is normal.
:::

:::proof
Choose compact sets \(K_n\) with \(\Omega=\bigcup_nK_n\) and \(K_n\subset\operatorname{Int}(K_{n+1})\) (13.3). Since \(\operatorname{dist}(K_n,K_{n+1}^c)>0\), take \(\delta_n<\tfrac12\operatorname{dist}(K_n,K_{n+1}^c)\), so that \(\bar D(z;2\delta_n)\subset K_{n+1}\) for all \(z\in K_n\). Let \(z\in K_n\), \(w\in D(z;\delta_n)\), \(f\in\mathcal F\), and \(M_{n+1}=\sup_{f\in\mathcal F}\|f\|_{K_{n+1}}\). Then by the Cauchy estimates,

$$
|f(z)-f(w)|=\Big|\int_{[z,w]}f'(\zeta)\,d\zeta\Big|\le\sup_{\zeta\in[z,w]}|f'(\zeta)|\,|z-w|\le\frac{\|f\|_{K_{n+1}}}{\delta_n}|z-w|\le\frac{M_{n+1}}{\delta_n}|z-w| .
$$

So \(\mathcal F\) is equicontinuous on each compact set. Apply Arzelà–Ascoli on each \(K_n\), by means of a diagonal process: every sequence in \(\mathcal F\) has a subsequence converging u.o.c.s. of \(\Omega\). ∎
:::

:::thm Theorem (Hurwitz)
Let \(\Omega\) be a region, \(f_n\in H(\Omega)\) zero free, and \(f_n\to f\) u.o.c.s. of \(\Omega\). Then either \(f\equiv0\) or \(f\) is zero free on \(\Omega\).
:::

:::proof 보충 (노트에는 증명이 없다)
Suppose \(f\not\equiv0\) and \(f(a)=0\). Zeros of \(f\) are isolated, so there is a circle \(\gamma\) about \(a\) (with its disc in \(\Omega\)) on which \(f\ne0\). On \(\gamma^*\), \(f_n'/f_n\to f'/f\) uniformly (10.28), so

$$
0=\frac{1}{2\pi i}\int_\gamma\frac{f_n'}{f_n}\,dz\;\to\;\frac{1}{2\pi i}\int_\gamma\frac{f'}{f}\,dz\ge1
$$

by the argument principle. Contradiction. ∎
:::

:::thm Corollary
Let \(\Omega\) be a region, \(f_n\in H(\Omega)\) one-to-one, and \(f_n\to f\) u.o.c.s. of \(\Omega\). Then \(f\) is constant or one-to-one.
:::

:::proof
Suppose \(f\) is nonconstant and let \(z_1\ne z_2\). Choose a small neighborhood \(V\) of \(z_1\) with \(z_2\notin\bar V\) and \(\Omega\setminus\bar V\) connected. Then \(f-f(z_1)\not\equiv0\) on \(\Omega\setminus\bar V\) (otherwise \(f\) is constant by the identity theorem). Note:

1. \(f_n-f_n(z_1)\to f-f(z_1)\) u.o.c.s. of \(\Omega\setminus\bar V\).
2. \(f_n-f_n(z_1)\) is zero free on \(\Omega\setminus\bar V\): \(f_n(z_3)=f_n(z_1)\)이면 one-to-one이라 \(z_3=z_1\in V\).

By Hurwitz, \(f-f(z_1)\) is zero free on \(\Omega\setminus\bar V\). Hence \(f(z_2)\ne f(z_1)\). ∎
:::
