---
chapter: Chapter 11. Harmonic Functions
title: 11.4 The Poisson Integral
---
:::def Definition (Poisson integral)
Let \(\mathbb T=\{z\in\mathbb C:|z|=1\}\) (unit circle) and \(f\in L^1(\mathbb T)\) (\(2\pi\)-periodic function on \(\mathbb R\), integrable over one period). The **Poisson integral** of \(f\) is

$$
P[f](re^{i\theta})=\int_{-\pi}^{\pi}P_r(\theta-t)\,f(t)\,\frac{dt}{2\pi}.
$$
:::

:::fix 교정
노트의 "\(f\in L^1(\mathbb R)\), \(2\pi\)-periodic"은 그대로는 \(0\)function만 가능하다. 한 주기 위에서 integral 가능하다는 뜻이다.
:::

:::thm Theorem 11.7
If \(f\in L^1(\mathbb T)\), then \(P[f]\in h(\mathbb D)\) (**harmonic**).
:::

:::proof
WLOG \(f\) is real (\(f=u+iv\in h(\mathbb D)\iff u,v\in h(\mathbb D)\)). Then

$$
P[f](z)=\int_{-\pi}^{\pi}\operatorname{Re}\Big[\frac{e^{it}+z}{e^{it}-z}\Big]f(t)\,\frac{dt}{2\pi}=\operatorname{Re}\Big[\int_{-\pi}^{\pi}\frac{e^{it}+z}{e^{it}-z}f(t)\,\frac{dt}{2\pi}\Big]
$$

$$
=\operatorname{Re}\Big[\int_{-\pi}^{\pi}\frac{e^{it}f(t)}{e^{it}-z}\,\frac{dt}{2\pi}\Big]+\operatorname{Re}\Big[z\int_{-\pi}^{\pi}\frac{f(t)}{e^{it}-z}\,\frac{dt}{2\pi}\Big].
$$

\(e^{it}f(t)\,dt/2\pi\) and \(f(t)\,dt/2\pi\) are complex measures, so both integrals are representable by power series, hence holomorphic in \(\mathbb D\). So \(P[f]\) is the real part of a holomorphic function, and therefore harmonic. ∎
:::

:::fix 교정
노트는 마지막에 \(P[f]\in H(\mathbb D)\)를 거쳐 \(h(\mathbb D)\)라고 적었다. \(P[f]\)는 holomorphic function의 **real part**라서 harmonic이지만, 일반적으로 holomorphic은 아니다.
:::

:::thm Theorem 11.8
For \(f\in C(\mathbb T)\) define

$$
Hf=\begin{cases}f, & z\in\mathbb T,\\ P[f], & z\in\mathbb D.\end{cases}
$$

Then \(Hf\in h(\mathbb D)\cap C(\bar{\mathbb D})\).
:::

:::proof case 1: \(f\) a trigonometric polynomial
Let \(f(t)=\sum_{n=-N}^{N}c_ne^{int}\). Since \(\{e^{int}\}\) is orthogonal,

$$
P[f](re^{i\theta})=\int_{-\pi}^{\pi}\Big(\sum_{n=-\infty}^{\infty}r^{|n|}e^{in(\theta-t)}\Big)\Big(\sum_{m=-N}^{N}c_me^{imt}\Big)\frac{dt}{2\pi}=\sum_{n=-N}^{N}r^{|n|}c_ne^{in\theta}.
$$

This is a combination of \(z^n\) and \(\bar z^{\,n}\), so it is harmonic in \(\mathbb D\), continuous on \(\bar{\mathbb D}\), and equals \(f\) on \(\mathbb T\).
:::

:::proof case 2: \(f\in C(\mathbb T)\)
Pick trigonometric polynomials \(g_1,g_2,\dots\) with \(\|g_k-f\|_{L^\infty(\mathbb T)}\to0\) (uniformly dense: Sec. 4.24, completeness of the trigonometric system, or Stone–Weierstrass).

For every \(g\in C(\mathbb T)\), since \(P_r>0\) and \(\int P_r\,dt/2\pi=1\),

$$
|P[g](re^{i\theta})|=\Big|\int_{-\pi}^{\pi}P_r(\theta-t)g(t)\,\frac{dt}{2\pi}\Big|\le\|g\|_{L^\infty(\mathbb T)}\cdot1 .
$$

Hence, for all \(r\in[0,1)\) and \(\theta\),

$$
|P[g_k]-P[f]|=|P[g_k-f]|\le\|g_k-f\|_{L^\infty(\mathbb T)}\to0,
$$

and on \(\mathbb T\), \(Hg_k-Hf=g_k-f\). Therefore \(\|Hg_k-Hf\|_{L^\infty(\bar{\mathbb D})}\to0\), i.e. \(Hg_k\rightrightarrows Hf\) on \(\bar{\mathbb D}\). So \(Hf\in C(\bar{\mathbb D})\); harmonicity in \(\mathbb D\) is Theorem 11.7. ∎
:::

:::fix 교정
case 1에서 노트는 \(\sum r^{|n|}c_ne^{in\theta}\in H(\mathbb D)\)라고 적었다. 음수 \(n\)의 항은 \(\bar z^{|n|}\)이므로 holomorphic이 아니라 harmonic이다. 또 case 2의 inequality는 "\(P_r\)가 decreasing function"가 아니라 \(P_r>0\)과 integral값 \(1\)에서 나온다.
:::
