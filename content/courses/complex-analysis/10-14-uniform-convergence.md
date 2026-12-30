---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.14 Uniform Convergence on Compact Sets
---
:::def Definition 10.27
A sequence \(\{f_j\}\) of functions in \(\Omega\) is said to **convergence to \(f\) uniformly on compact subsets of \(\Omega\)** (u.o.c.s.) if for every compact \(K\subset\Omega\) and every \(\varepsilon>0\) there is \(N=N(K,\varepsilon)\) such that for all \(j>N\) and all \(z\in K\), \(|f_j(z)-f(z)|<\varepsilon\).
:::

:::thm Theorem 10.28
Let \(f_1,f_2,\dots\in H(\Omega)\) and \(f_j\to f\) u.o.c.s. in \(\Omega\). Then

(1) \(f\in H(\Omega)\),

(2) \(f_j'\to f'\) u.o.c.s. in \(\Omega\).
:::

:::proof (1)
By the uniform limit theorem \(f\in C(\Omega)\) (\(\because f_j\in H(\Omega)\Rightarrow f_j\in C(\Omega)\)). By Cauchy's theorem, for every triangle \(\Delta\subset\Omega\),

$$
0=\int_{\partial\Delta}f_j\,dz\;\longrightarrow\;\int_{\partial\Delta}f\,dz\qquad(\text{uniform convergence}),
$$

so \(\int_{\partial\Delta}f\,dz=0\). By Morera's theorem, \(f\in H(\Omega)\).
:::

:::proof (2)
It suffices to consider closed discs (\(\because\) a compact set is covered by finitely many discs). Take \(a\) and \(r>0\) with \(\bar D(a;2r)\subset\Omega\). For every \(z_0\in\bar D(a;r)\) we have \(\bar D(z_0;r)\subset\bar D(a;2r)\). Let \(M_j=\max_{|z-a|=2r}|f_j-f|\). By Cauchy's estimate and the maximum modulus theorem,

$$
|f_j'(z_0)-f'(z_0)|=|(f_j-f)'(z_0)|\le\frac1r\max_{|z-z_0|=r}|f_j(z)-f(z)|\le\frac1r\max_{|z-a|=2r}|f_j(z)-f(z)|=\frac{M_j}{r}\to0
$$

as \(j\to\infty\) (\(\because f_j\to f\) uniformly on \(\partial D(a;2r)\)). Hence

$$
\max_{|z-a|\le r}|f_j'(z)-f'(z)|\to0,
$$

so \(f_j'\to f'\) uniformly on \(\bar D(a;r)\), and therefore on \(K\). ∎
:::

:::fix 교정
노트는 \(\bar D(a;r)\subset\Omega\)만 가정하고 radius \(2r\)인 circle을 쓴다. \(\bar D(a;2r)\subset\Omega\)가 되도록 \(r\)를 잡아야 한다.
:::
