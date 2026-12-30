---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.7 Cauchy's Theorem in a Convex Set
---
:::thm Theorem 10.14 (Cauchy's theorem in a convex set)
Suppose \(\Omega\) is a convex open set, \(p\in\Omega\), and \(f\in H(\Omega\setminus\{p\})\cap C(\Omega)\). Then there is \(F\in H(\Omega)\) with \(F'=f\) on \(\Omega\). Consequently \(\int_\gamma f\,dz=0\) for every closed path \(\gamma\) in \(\Omega\).
:::

:::proof
Fix \(a\in\Omega\) and define

$$
F(z)=\int_{[a,z]}f(\zeta)\,d\zeta,
$$

where \([a,z]\) is the straight line from \(a\) to \(z\). Let \(z,z_0\in\Omega\). By Theorem 10.13, \(\int_{\partial\Delta}f\,d\zeta=0\) for the triangle with vertices \(a,z_0,z\). So, fixing \(z_0\),

$$
F(z)-F(z_0)=\int_{[z_0,z]}f\,d\zeta .
$$

Hence

$$
\frac{F(z)-F(z_0)}{z-z_0}-f(z_0)=\frac{1}{z-z_0}\int_{[z_0,z]}\big(f(\zeta)-f(z_0)\big)\,d\zeta,
$$

and

$$
\left|\frac{F(z)-F(z_0)}{z-z_0}-f(z_0)\right|\le\frac{1}{|z-z_0|}\,\|f-f(z_0)\|_{[z_0,z]}\,|z-z_0|
=\|f-f(z_0)\|_{[z_0,z]}\;\longrightarrow\;0
$$

as \(z\to z_0\), by the continuity of \(f\). Therefore \(F'=f\) on \(\Omega\). ∎
:::
