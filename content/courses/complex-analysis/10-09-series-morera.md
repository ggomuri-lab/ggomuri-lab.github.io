---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.9 Power Series Representation and Morera's Theorem
---
:::thm Theorem 10.16
Every holomorphic function is locally represented by a power series.
:::

:::proof
Let \(f\in H(\Omega)\), \(a\in\Omega\), and choose \(r\) such that \(\bar D(a;r)\subset\Omega\). Let \(\gamma(t)=a+re^{it}\ (0\le t\le2\pi)\) and \(z\in D(a;r)\). Then

$$
\operatorname{Ind}_\gamma(a)=\frac{1}{2\pi i}\int_0^{2\pi}\frac{rie^{i\theta}}{re^{i\theta}}\,d\theta=1
\;\Longrightarrow\;\operatorname{Ind}_\gamma(z)=1\quad\forall z\in D(a;r)\quad(\text{by Thm 10.10}).
$$

By the CIF (center \(a\), radius \(r\)인 circle을 counterclockwise로 도는 integral),

$$
f(z)=\frac{1}{2\pi i}\oint_{|\zeta-a|=r}\frac{f(\zeta)}{\zeta-z}\,d\zeta
=\frac{1}{2\pi i}\int_0^{2\pi}\frac{f(a+re^{it})}{(a+re^{it})-z}\,ire^{it}\,dt
=\int_0^{2\pi}\frac{d\mu(t)}{\gamma(t)-z},
$$

where \(d\mu(t)=\frac{r}{2\pi}f(a+re^{it})e^{it}\,dt\) is a complex measure. So by Theorem 10.7, \(f\) can be expressed as a power series in \(D(a;r)\). ∎
:::

:::fix 교정
노트의 손글씨 주석은 "clockwise"으로 읽히는데, \(t\)가 증가할 때 \(a+re^{it}\)는 counterclockwise로 돈다.
:::

:::thm Corollary
If \(f\in H(\Omega)\), then \(f'\in H(\Omega)\).
:::

:::proof
Theorem 10.6: if \(f\) is representable by power series in \(\Omega\), then \(f\in H(\Omega)\) and \(f'\) is also representable by power series in \(\Omega\). Theorem 10.16: every \(f\in H(\Omega)\) is representable by power series in \(\Omega\). Hence \(f'\in H(\Omega)\). ∎
:::

:::note Remark
representable by power series \(\iff\) holomorphic.
:::

The Cauchy theorem has a useful converse.

:::thm 10.17 Morera's theorem
Suppose \(f\in C(\Omega)\) and \(\int_{\partial\Delta}f\,dz=0\) for every closed triangle \(\Delta\subset\Omega\). Then \(f\in H(\Omega)\).
:::

:::proof
Let \(V\subset\Omega\) be a convex open set and \(a\in V\). Define

$$
F(z)=\int_{[a,z]}f(\zeta)\,d\zeta,\qquad z\in V.
$$

Since \(\int_{\partial\Delta}f\,dz=0\) for all \(\Delta\subset V\) (by assumption), the argument of Theorem 10.14 gives \(F'=f\) on \(V\). Thus \(F\in H(V)\), and by the corollary above \(f=F'\in H(V)\). Since \(V\) was arbitrary, \(f\in H(\Omega)\). ∎
:::

:::fix 교정·보충
노트는 \(F'=f\)에서 증명을 끝낸다. \(f\)가 holomorphic이라는 결론에는 "holomorphic function의 derivative는 holomorphic"(위의 corollary)이 한 번 더 필요하다. 노트의 질문 "open set에는 항상 convex set이 있는가?"의 답: open set의 각 점은 그 안에 들어가는 disc(convex set)을 가진다.
:::

:::note Remark
\(f\in C(\Omega)\)일 때: power series로 표현 \(\iff\) holomorphic \(\iff\) 모든 triangle에서 \(\int_{\partial\Delta}f\,dz=0\).
:::

:::ex Example of Morera's theorem
Define

$$
G(z)=\int_{-\infty}^{\infty}\varphi(t)\left[\frac{\sin(z-t)}{z-t}\right]^2dt,\qquad\varphi\in L^1(\mathbb R).
$$

Then \(G\) is entire.

Sketch of the idea:

(i) \(G\) is well defined, i.e. \(\varphi(t)\left|\frac{\sin(z-t)}{z-t}\right|^2\in L^1(\mathbb R)\).

(ii) \(G\) is continuous (by LDCT, after finding a dominating function).

(iii) Apply Morera's theorem and Fubini's theorem: \(G\in H(\mathbb C)\).
:::
