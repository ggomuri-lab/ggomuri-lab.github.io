---
chapter: Chapter 11. Harmonic Functions
title: 11.5 Poisson Representation of Harmonic Functions
---
:::thm Lemma
Let \(u\in h(\mathbb D)\cap C(\bar{\mathbb D})\) with \(u=0\) on \(\mathbb T\). Then \(u\equiv0\) on \(\mathbb D\).
:::

:::proof
WLOG \(u\) is real. Suppose \(u(z_0)\ne0\) for some \(z_0\in\mathbb D\); WLOG \(u(z_0)>0\) (필요하면 \(-u\)를 쓴다). Choose \(\varepsilon\) with \(u(z_0)>\varepsilon>0\) and put

$$
g(z)=u(z)+\varepsilon|z|^2 .
$$

Then \(g\in C(\bar{\mathbb D})\), \(g=\varepsilon\) on \(\mathbb T\), and \(g(z_0)=u(z_0)+\varepsilon|z_0|^2\ge u(z_0)>\varepsilon\). boundary에서는 값이 \(\varepsilon\)인데 속에 \(\varepsilon\)보다 큰 값이 있으므로, \(g\) has its maximum at some \(z_1\in\mathbb D\) (compactness guarantees existence).

Hence \(g_{xx}(z_1)\le0\) and \(g_{yy}(z_1)\le0\), so \(\Delta g(z_1)\le0\). But

$$
\Delta g(z_1)=\Delta u(z_1)+\varepsilon\,\Delta|z|^2=0+4\varepsilon>0
$$

(\(\Delta|z|^2=4\partial\bar\partial(z\bar z)=4\partial z=4\)). Contradiction. ∎
:::

:::note 노트의 "why?"
\(z_1\)이 maximum면 \(x\) 방향 한 side수 function \(x\mapsto g(x+iy_1)\)도 \(x_1\)에서 최대다. calculus의 2차 derivative 판정으로 \(g_{xx}(z_1)\le0\)이고, \(y\)도 같다.
:::

:::thm Theorem 11.9
(1) If \(u\in h(\mathbb D)\cap C(\bar{\mathbb D})\), then \(u=P[u^*]\) on \(\mathbb D\), where \(u^*=u|_{\mathbb T}\).

(2) If in addition \(u\) is real, then \(u=\operatorname{Re}f\), where

$$
f(z)=\int_{-\pi}^{\pi}\frac{e^{it}+z}{e^{it}-z}\,u(e^{it})\,\frac{dt}{2\pi}\in H(\mathbb D).
$$
:::

:::proof
(1) Let \(v=Hu^*\), so \(v=P[u^*]\) in \(\mathbb D\) and \(v\in h(\mathbb D)\cap C(\bar{\mathbb D})\) (Theorem 11.8). Then \(u-v\in h(\mathbb D)\cap C(\bar{\mathbb D})\) and \(u-v=0\) on \(\mathbb T\). By the lemma, \(u=v\) on \(\mathbb D\).

(2) Since \(u^*\) is real,

$$
P[u^*](z)=\int_{-\pi}^{\pi}\operatorname{Re}\Big[\frac{e^{it}+z}{e^{it}-z}\Big]u^*(t)\,\frac{dt}{2\pi}=\operatorname{Re}f(z).
$$

By (1), \(u=P[u^*]\) on \(\mathbb D\), so \(u=\operatorname{Re}f\). ∎
:::

:::thm Theorem
Every real harmonic function on a region is **locally** the real part of a holomorphic function.
:::

:::note
disc마다 잡는 holomorphic function은 서로 다를 수 있다.
:::

:::note Remark
harmonic 성질은 constant multiple, translation 등으로 깨지지 않는다. 따라서 unit disc의 결과를 임의의 center와 radius의 disc에서 쓸 수 있다.
:::
