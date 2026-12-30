---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.8 Cauchy's Integral Formula
---
:::thm 10.15 Cauchy integral formula (CIF) for a convex set
Let \(\Omega\) be convex (open), \(f\in H(\Omega)\), and \(\gamma\) a closed path in \(\Omega\). If \(z\in\Omega\setminus\gamma^*\), then

$$
f(z)\cdot\operatorname{Ind}_\gamma(z)=\frac{1}{2\pi i}\int_\gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta .
$$

The case of greatest interest is, of course, \(\operatorname{Ind}_\gamma(z)=1\).
:::

:::proof
Fix \(z\in\Omega\setminus\gamma^*\) and consider

$$
g(w)=\begin{cases}\dfrac{f(w)-f(z)}{w-z}, & w\in\Omega,\ w\ne z,\\[4pt] f'(z), & w=z.\end{cases}
$$

Then \(g\in C(\Omega)\cap H(\Omega\setminus\{z\})\). By Cauchy's theorem for a convex set, \(\int_\gamma g(w)\,dw=0\), that is,

$$
\int_\gamma\frac{f(w)-f(z)}{w-z}\,dw=0
\iff
\frac{1}{2\pi i}\int_\gamma\frac{f(w)}{w-z}\,dw=\frac{1}{2\pi i}\int_\gamma\frac{f(z)}{w-z}\,dw
=f(z)\cdot\frac{1}{2\pi i}\int_\gamma\frac{dw}{w-z}=f(z)\operatorname{Ind}_\gamma(z).\quad∎
$$
:::

:::note Remark: derivatives

$$
f'(z)\operatorname{Ind}_\gamma(z)=\frac{1}{2\pi i}\int_\gamma\frac{f(\zeta)}{(\zeta-z)^2}\,d\zeta
$$

(\(\operatorname{Ind}_\gamma\) is constant on each component, so it may be treated as a constant near \(z\)). In general,

$$
f^{(n)}(z)\cdot\operatorname{Ind}_\gamma(z)=\frac{n!}{2\pi i}\int_\gamma\frac{f(\zeta)}{(\zeta-z)^{n+1}}\,d\zeta .
$$
:::

:::fix 교정
노트의 일반 formula에는 \(n!\)이 빠져 있다. integral을 \(z\)에 대해 \(n\)번 differentiate하면 \(n!\)이 나온다.
:::
