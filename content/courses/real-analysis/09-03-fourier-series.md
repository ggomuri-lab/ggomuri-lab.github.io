---
chapter: Chapter 9. Fourier Transforms
title: 9.3 The Inversion Problem
---
For Fourier series, with

$$
c_n=\frac{1}{2\pi}\int_{-\pi}^{\pi}f(x)\,e^{-inx}\,dx\qquad(n\in\mathbb Z),
$$

the **inversion formula** is \(f(x)=\sum_{-\infty}^{\infty}c_ne^{inx}\).

:::note 9.4 What is known
For a \(2\pi\)-periodic \(f\in L^2\) the partial sums \(s_n\) satisfy \(\|s_n-f\|_2\to0\). This does not by itself say that \(s_n(x)\to f(x)\) at every point, or even give a formula valid for \(f\in L^1\).
:::

:::thm Absolutely convergent Fourier series
Let \(f\in L^1(\mathbb T)\) with Fourier coefficients \(c_n\) and \(\sum|c_n|<\infty\). Then the Fourier series of \(f\) converges to \(f\) a.e.
:::

:::proof
Put \(g(x)=\sum_{-\infty}^{\infty}c_ne^{inx}\). By the Weierstrass M-test the series converges uniformly, so \(g\) is continuous. Integrating term by term, the Fourier coefficients of \(g\) are

$$
\frac{1}{2\pi}\int_{-\pi}^{\pi}g(x)e^{-ikx}\,dx=\sum_{n}\frac{1}{2\pi}\int_{-\pi}^{\pi}c_ne^{i(n-k)x}\,dx=c_k .
$$

So \(f\) and \(g\) have the same Fourier coefficients. By the uniqueness theorem \(f=g\) a.e. ∎
:::

:::fix 교정
노트는 \(g\)의 Fourier coefficient를 \(\frac{1}{2\pi}c_k\)로 적었는데 \(c_k\)이다. 그래야 \(f=g\) a.e.가 나온다.
:::
