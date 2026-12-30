---
chapter: Chapter 13. Approximations by Rational Functions
title: 13.4 Simply Connected Regions
---
:::def Recall
A closed curve \(\gamma\) in \(X\) is **null-homotopic** if it is homotopic to a constant curve. If every closed curve in \(X\) is null-homotopic, \(X\) is **simply connected**.
:::

:::thm Theorem 13.11
For a region \(\Omega\subset\mathbb C\), the following are equivalent.

(a) \(\Omega\) is homeomorphic to \(\mathbb D=D(0;1)\).

(b) \(\Omega\) is simply connected.

(c) \(\operatorname{Ind}_\gamma=0\) on \(S^2\setminus\Omega\) for every closed path \(\gamma\) in \(\Omega\).

(d) \(S^2\setminus\Omega\) is connected.

(e) Every \(f\in H(\Omega)\) is a u.o.c.s. limit of polynomials.

(f) \(\int_\gamma f(z)\,dz=0\) for every \(f\in H(\Omega)\) and every closed path \(\gamma\) in \(\Omega\).

(g) Every \(f\in H(\Omega)\) has \(F\in H(\Omega)\) with \(F'=f\).

(h) Every zero free \(f\in H(\Omega)\) has \(g\in H(\Omega)\) with \(f=e^g\).

(j) Every zero free \(f\in H(\Omega)\) has \(\varphi\in H(\Omega)\) with \(f=\varphi^2\).
:::

:::note Remark
(h)는 \(f\)가 \(\Omega\)에서 **holomorphic logarithm**을 가진다는 뜻이고, (j)는 **holomorphic square root**를 가진다는 뜻이다.
:::

:::proof (a) ⇒ (b) ⇒ (c)
(a) ⇒ (b): trivial (\(\mathbb D\) is simply connected).

(b) ⇒ (c): \(\gamma\) is homotopic to a constant path, whose index is \(0\); apply Theorem 10.40.
:::

:::proof (c) ⇒ (d)
Suppose not: \(S^2\setminus\Omega=K\cup H\) with \(K,H\) nonempty closed and disjoint; WLOG \(\infty\in H\). Let \(W=\Omega\cup K=S^2\setminus H\), which is open in \(\mathbb C\), and \(K\subset W\) is compact (\(\infty\notin K\)). By Theorem 13.5 there is a cycle \(\Gamma\) in \(W\setminus K=\Omega\) with

$$
f(z)=\frac{1}{2\pi i}\int_\Gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta\qquad(z\in K,\ f\in H(W)).
$$

With \(f=1\): \(\operatorname{Ind}_\Gamma=1\) on \(K\). But \(\Gamma\) is a cycle in \(\Omega\) and \(K\subset S^2\setminus\Omega\), so (c) gives \(\operatorname{Ind}_\Gamma=0\) on \(K\). Contradiction.
:::

:::proof (d) ⇒ (e) ⇒ (f)
(d) ⇒ (e): Runge (Theorem 13.9 with \(A=\{\infty\}\); compact set 위에서는 13.7).

(e) ⇒ (f): take polynomials \(P_n\to f\) u.o.c.s. Then

$$
\int_\gamma f(z)\,dz=\lim_{n\to\infty}\int_\gamma P_n(z)\,dz=0
$$

by Cauchy's theorem (따라서 boundary에 상관없이 \(f\)의 integral은 \(0\)).
:::

:::proof (f) ⇒ (g)
Fix \(z_0\in\Omega\) and define \(F(z)=\int_{\Gamma(z)}f(\zeta)\,d\zeta\), where \(\Gamma(z)\) is any path in \(\Omega\) from \(z_0\) to \(z\) (well-defined by (f)). Let \(a\in\Omega\), \(D(a;r)\subset\Omega\). For \(z\in D(a;r)\), \(z\ne a\),

$$
\frac{F(z)-F(a)}{z-a}=\frac{1}{z-a}\int_{[a,z]}f(\zeta)\,d\zeta\;\to f(a)
$$

by continuity of \(f\). So \(F'=f\) on \(\Omega\).
:::

:::proof (g) ⇒ (h) ⇒ (j) ⇒ (a)
(g) ⇒ (h): \(f\) is zero free, so \(f'/f\in H(\Omega)\) and there is \(F\) with \(F'=f'/f\). Then

$$
(e^{-F}f)'=-F'e^{-F}f+e^{-F}f'=0,
$$

so \(f=\text{const}\cdot e^F=e^g\) for some \(g\) (\(g=\log f\)).

(h) ⇒ (j): \(f=e^g=(e^{g/2})^2\); take \(\varphi=e^{g/2}\).

(j) ⇒ (a): \(\Omega=\mathbb C\)이면 \(z\mapsto z/(1+|z|)\)가 homeomorphism이고, \(\Omega\ne\mathbb C\)이면 Riemann mapping theorem(14.8, 증명에서 (j)만 쓴다). ∎
:::

:::fix 교정
노트의 (g) ⇒ (h)에는 \(F'=(1/f)'=f'/f\)라고 적혀 있다. 필요한 것은 \(F'=f'/f\)이다. (d) ⇒ (e)는 region \(\Omega\) 전체에 대한 approximation이므로 13.7보다 13.9를 쓰는 것이 정확하다.
:::
