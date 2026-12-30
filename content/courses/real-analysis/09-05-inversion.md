---
chapter: Chapter 9. Fourier Transforms
title: 9.5 The Inversion and Uniqueness Theorems
---
:::thm 9.11 Inversion theorem
If \(f\in L^1\), \(\hat f\in L^1\) and

$$
g(x)=\int_{-\infty}^{\infty}\hat f(t)\,e^{itx}\,dm(t)\qquad(x\in\mathbb R),
$$

then \(g\in C_0\) and \(f=g\) a.e.
:::

:::proof 보충 풀이
\(g(x)\) is the Fourier transform of \(\hat f\) at \(-x\), so \(g\in C_0\) by Theorem 9.6. By Proposition 9.8,

$$
(f*h_\lambda)(x)=\int H(\lambda t)\,\hat f(t)\,e^{ixt}\,dm(t).
$$

As \(\lambda\to0\) the right side tends to \(g(x)\) for every \(x\) by the LDCT, since \(\hat f\in L^1\). By Theorem 9.10, \(f*h_\lambda\to f\) in \(L^1\), so a subsequence converges to \(f\) a.e. Hence \(f=g\) a.e. ∎
:::

:::thm 9.12 Uniqueness theorem
If \(f\in L^1\) and \(\hat f(t)=0\) for all \(t\in\mathbb R\), then \(f=0\) a.e.
:::

:::proof 보충 풀이
\(\hat f=0\in L^1\), so by the inversion theorem \(f(x)=\int0\,dm=0\) a.e. ∎
:::

:::fix 교정
노트의 \(g(x)=\int\hat f(t)e^{itx}\,dt\)는 9.1의 measure를 쓰는 \(dm(t)\)이다.
:::
