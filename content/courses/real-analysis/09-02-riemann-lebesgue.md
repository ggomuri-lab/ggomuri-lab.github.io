---
chapter: Chapter 9. Fourier Transforms
title: 9.2 Translation and the Riemann–Lebesgue Lemma
---
:::note Remark 9.3
By 9.2(b), the Fourier transform of \(\big(f(x+\alpha)-f(x)\big)/\alpha\) is

$$
\hat f(t)\,\frac{e^{it\alpha}-1}{\alpha}\to it\,\hat f(t)\qquad(\alpha\to0).
$$

So one expects the transform of \(f'\) to be \(it\hat f(t)\). This is true if \(f,f'\in L^1\) and \(f(x)=\int_{-\infty}^xf'(y)\,dy\), by integration by parts.
:::

:::thm 9.5
For a function \(f\) on \(\mathbb R\) and \(y\in\mathbb R\) let \(f_y(x)=f(x-y)\) (the translate of \(f\)). If \(1\le p<\infty\) and \(f\in L^p\), the map \(y\mapsto f_y\) is uniformly continuous from \(\mathbb R\) into \(L^p\).
:::

:::thm 9.6
If \(f\in L^1\), then \(\hat f\in C_0\) and \(\|\hat f\|_\infty\le\|f\|_1\).
:::

:::proof Boundedness and continuity
For all \(t\), \(|\hat f(t)|\le\int|f(x)e^{-itx}|\,dm(x)=\|f\|_1\). Let \(t_n\to t\). Then

$$
|\hat f(t_n)-\hat f(t)|\le\int|f(x)|\,\big|e^{-it_nx}-e^{-itx}\big|\,dm(x),
$$

and the integrand is at most \(2|f(x)|\). By the LDCT it tends to \(0\). So \(\hat f\) is continuous.
:::

:::proof Vanishing at infinity
Since \(e^{i\pi}=-1\),

$$
\hat f(t)=-\int f(x)\,e^{-it(x+\pi/t)}\,dm(x)=-\int f(x-\pi/t)\,e^{-itx}\,dm(x).
$$

Hence

$$
2\hat f(t)=\int e^{-itx}\big(f(x)-f(x-\pi/t)\big)\,dm(x),
$$

and \(2|\hat f(t)|\le\|f-f_{\pi/t}\|_1\). By Theorem 9.5 the right side tends to \(0\) as \(t\to\pm\infty\). ∎
:::

:::fix 교정
노트의 "\(e^{\pi}=-1\)"은 \(e^{i\pi}=-1\)이다.
:::
