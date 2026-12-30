---
chapter: Chapter 9. Fourier Transforms
title: 9.4 A Pair of Auxiliary Functions
---
Put

$$
H(t)=e^{-|t|},\qquad h_\lambda(x)=\int_{-\infty}^{\infty}H(\lambda t)\,e^{itx}\,dm(t)\qquad(\lambda>0).
$$

A simple computation gives

$$
h_\lambda(x)=\sqrt{\frac{2}{\pi}}\,\frac{\lambda}{\lambda^2+x^2},\qquad\int_{-\infty}^{\infty}h_\lambda(x)\,dm(x)=1 .
$$

Note that \(0<H(t)\le1\) and \(H(\lambda t)\to1\) as \(\lambda\to0\).

:::fix 교정
노트는 \(\int h_\lambda(x)\,dx=1\)이라고 적었는데 \(\int h_\lambda\,dm=1\)이다(\(dx\)로 적분하면 \(\sqrt{2\pi}\)).
:::

:::thm Proposition 9.8
If \(f\in L^1\), then

$$
(f*h_\lambda)(x)=\int_{-\infty}^{\infty}H(\lambda t)\,\hat f(t)\,e^{ixt}\,dm(t).
$$
:::

:::proof
By Fubini,

$$
(f*h_\lambda)(x)=\int f(x-y)\int H(\lambda t)\,e^{ity}\,dm(t)\,dm(y)=\int H(\lambda t)\int f(x-y)\,e^{ity}\,dm(y)\,dm(t),
$$

and the substitution \(y\mapsto x-y\) turns the inner integral into \(\hat f(t)e^{itx}\). ∎
:::

:::thm 9.9
If \(g\in L^\infty\) and \(g\) is continuous at \(x\), then

$$
\lim_{\lambda\to0}(g*h_\lambda)(x)=g(x).
$$
:::

:::proof
Since \(\int h_\lambda\,dm=1\),

$$
(g*h_\lambda)(x)-g(x)=\int\big(g(x-y)-g(x)\big)h_\lambda(y)\,dm(y).
$$

Note that \(h_\lambda(y)=\lambda^{-1}h_1(y/\lambda)\). With \(y=\lambda s\),

$$
(g*h_\lambda)(x)-g(x)=\int\big(g(x-\lambda s)-g(x)\big)h_1(s)\,dm(s).
$$

The integrand is dominated by \(2\|g\|_\infty h_1(s)\) and tends to \(0\) as \(\lambda\to0\), since \(g\) is continuous at \(x\). Apply the LDCT. ∎
:::

:::thm 9.10
If \(1\le p<\infty\) and \(f\in L^p\), then

$$
\lim_{\lambda\to0}\|f*h_\lambda-f\|_p=0.
$$
:::

:::proof
Since \(h_\lambda\in L^q\) for the conjugate exponent \(q\), \((f*h_\lambda)(x)\) is defined for every \(x\). \(h_\lambda\,dm\) is a probability measure and \(s\mapsto s^p\) is convex, so by Jensen's inequality

$$
|(f*h_\lambda)(x)-f(x)|^p\le\int|f(x-y)-f(x)|^p\,h_\lambda(y)\,dm(y).
$$

Integrating in \(x\) and using Fubini, with \(f_y(x)=f(x-y)\),

$$
\|f*h_\lambda-f\|_p^p\le\int\|f_y-f\|_p^p\,h_\lambda(y)\,dm(y).
$$

The function \(g(y)=\|f_y-f\|_p^p\) is bounded and continuous (Theorem 9.5) with \(g(0)=0\). Since \(h_\lambda\) is even, the right side is \((g*h_\lambda)(0)\), which tends to \(g(0)=0\) by Theorem 9.9. ∎
:::
