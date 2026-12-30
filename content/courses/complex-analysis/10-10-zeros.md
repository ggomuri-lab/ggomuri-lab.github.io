---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.10 Zeros and the Identity Theorem
---
:::def Definition (zero set)
For \(f\in H(\Omega)\), \(Z(f)=\{z\in\Omega:\ f(z)=0\}\).
:::

:::thm Theorem 10.18
Let \(f\in H(\Omega)\) with \(\Omega\) a region.

(1) If \(Z(f)\) has a limit point in \(\Omega\), then \(Z(f)=\Omega\).

(2) If \(Z(f)\) has no limit point in \(\Omega\), then for every \(a\in Z(f)\) there is \(m=m(a)\ge1\) (**multiplicity**) such that \(f(z)=(z-a)^m g(z)\) for some \(g\in H(\Omega)\) with \(g(a)\ne0\).
:::

:::fix 교정
노트에는 \(m\ge0\), \(f(z)=f(a)+(z-a)^mg(z)\)로 적혀 있다. \(a\in Z(f)\)이므로 \(f(a)=0\)이고 \(m\ge1\)이다.
:::

:::proof \(A\) = limit points of \(Z(f)\) is open and closed
Let \(A\) be the set of limit points of \(Z(f)\) in \(\Omega\). Since \(f\) is continuous and \(\{0\}\) is closed, \(Z(f)\) is closed in \(\Omega\), so \(A\subset Z(f)\). Claim: \(A\) is also open (then \(A=\emptyset\) or \(A=\Omega\) by connectedness).

Let \(a\in Z(f)\) and choose \(r>0\) with \(D(a;r)\subset\Omega\). Write

$$
f(z)=\sum_{n=1}^{\infty}c_n(z-a)^n,\qquad z\in D(a;r)\quad(c_0=f(a)=0).
$$

Assume \(f\not\equiv0\) on \(D(a;r)\). Then there is a smallest positive integer \(m\) with \(c_m\ne0\):

$$
f(z)=\sum_{n=m}^{\infty}c_n(z-a)^n=(z-a)^m\sum_{n=m}^{\infty}c_n(z-a)^{n-m}=(z-a)^m\sum_{k=0}^{\infty}c_{k+m}(z-a)^k .
$$

Let \(g(z)=\sum_{k=0}^{\infty}c_{k+m}(z-a)^k\); \(g\) is holomorphic near \(a\) and \(g(a)=c_m\ne0\). By continuity of \(g\) there is a disc around \(a\) on which \(g\ne0\), so \(a\) is an isolated point of \(Z(f)\).

Contrapositive: if \(a\) is a limit point of \(Z(f)\), then \(f\equiv0\) in a neighborhood of \(a\). Hence \(a\) is an interior point of \(A\), and \(A\) is open.
:::

:::proof (1) and (2)
(1) \(A\ne\emptyset\). Let \(B=\Omega\setminus A\). \(A\) is closed (it is the set of limit points of \(Z(f)\)), so \(B\) is open, and \(\Omega=A\cup B\) is a disjoint union of open sets. Since \(\Omega\) is connected and \(A\ne\emptyset\), \(A=\Omega\).

(2) Define

$$
g(z)=\begin{cases}(z-a)^{-m}f(z), & z\in\Omega\setminus\{a\},\\ c_m, & z=a.\end{cases}
$$

Then clearly \(g\in H(\Omega)\) and \(f(z)=(z-a)^m g(z)\). ∎
:::

:::thm Corollary
If \(f\in H(\Omega)\) (\(\Omega\) a region) and \(f\not\equiv0\), then \(Z(f)\) is at most countable (finite or countable).
:::

:::proof
\(Z(f)\) uncountable이면 \(\Omega\) 안에 limit point가 생긴다(Bolzano–Weierstrass).
:::

:::note 보충
\(\Omega\)는 compact set의 countable union이다. 각 compact set에 zero가 무한히 많으면 그 안에 limit point가 있으므로, limit point가 없으면 zero는 countable 개다.
:::

:::thm Corollary (Identity theorem)
Let \(\Omega\) be a region, \(f,g\in H(\Omega)\), and \(z_n\to z_0\) in \(\Omega\) with \(z_n\ne z_0\).

(1) If \(f(z_n)=0\) for all \(n\in\mathbb N\), then \(f\equiv0\).

(2) If \(f(z_n)=g(z_n)\) for all \(n\in\mathbb N\), then \(f\equiv g\).
:::

:::fix 교정
노트에는 \(z_n\ne z_0\) 조건이 없다. 이 조건이 없으면 \(z_n=z_0\)인 constant sequence로도 가정이 성립해 theorem이 거짓이 된다.
:::

:::proof
(1) \(z_0\) is a limit point of \(Z(f)\), so by 10.18, \(Z(f)=\Omega\), i.e. \(f\equiv0\).

(2) Put \(h=f-g\). Then \(z_0\) is a limit point of \(Z(h)\), so \(h\equiv0\) by (1). Therefore \(f\equiv g\). ∎
:::

:::note If \(\Omega\) is not connected, the theorem fails
If \(\Omega=\Omega_0\cup\Omega_1\) with \(\Omega_0,\Omega_1\) disjoint open sets, put

$$
f(z)=\begin{cases}0, & z\in\Omega_0,\\ 1, & z\in\Omega_1.\end{cases}
$$

Then \(f\) vanishes on \(\Omega_0\) but \(f\not\equiv0\).
:::
