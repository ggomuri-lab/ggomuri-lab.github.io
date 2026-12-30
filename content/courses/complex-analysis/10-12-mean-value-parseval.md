---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.12 Mean Value Property and Parseval's Identity
---
:::thm Theorem (mean value property)
Let \(f\in H(\bar D(a;r))\) (closed disc를 포함하는 open set에서 holo). Then

$$
f(a)=\frac{1}{2\pi}\int_0^{2\pi}f(a+re^{i\theta})\,d\theta .
$$
:::

:::proof
By the CIF with \(\gamma(t)=a+re^{it}\),

$$
f(a)=\frac{1}{2\pi i}\oint_{|\zeta-a|=r}\frac{f(\zeta)}{\zeta-a}\,d\zeta=\frac{1}{2\pi}\int_0^{2\pi}f(a+re^{i\theta})\,d\theta .\quad∎
$$
:::

:::thm Theorem 10.22 (Parseval's identity)
If \(f\in H(\bar D(a;r))\), then

$$
\sum_{n=0}^{\infty}\left|\frac{f^{(n)}(a)}{n!}\right|^2r^{2n}=\frac{1}{2\pi}\int_0^{2\pi}|f(a+re^{i\theta})|^2\,d\theta .
$$
:::

:::proof
For \(|z-a|\le r\), \(f(z)=\sum_{n=0}^{\infty}\dfrac{f^{(n)}(a)}{n!}(z-a)^n\), so

$$
f(a+re^{i\theta})=\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}r^n\,e^{in\theta}.
$$

Recall that \(\{e^{in\theta}\}_{n\in\mathbb Z}\) is an orthonormal basis of \(L^2\). Multiplying by \(e^{-in\theta}\),

$$
f(a+re^{i\theta})e^{-in\theta}=\sum_{k=0}^{\infty}\frac{f^{(k)}(a)}{k!}r^k e^{i(k-n)\theta},
$$

and since \(\int_0^{2\pi}e^{i(k-n)\theta}d\theta\) is \(2\pi\) for \(k=n\) and \(0\) for \(k\ne n\),

$$
\frac{f^{(n)}(a)}{n!}r^n=\frac{1}{2\pi}\int_0^{2\pi}f(a+re^{i\theta})\,e^{-in\theta}\,d\theta .\tag{*}
$$

Now write \(|f|^2=f\cdot\bar f\) and expand \(f\) (the series converges uniformly on the circle):

$$
\frac{1}{2\pi}\int_0^{2\pi}|f(a+re^{i\theta})|^2d\theta
=\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}r^n\cdot\frac{1}{2\pi}\int_0^{2\pi}\overline{f(a+re^{i\theta})}\,e^{in\theta}\,d\theta .
$$

Since \(\overline{f(a+re^{i\theta})e^{-in\theta}}=\overline{f(a+re^{i\theta})}\,e^{in\theta}\), by \((*)\) the last integral is \(\overline{f^{(n)}(a)r^n/n!}\). Hence

$$
\frac{1}{2\pi}\int_0^{2\pi}|f|^2d\theta=\sum_{n=0}^{\infty}\left|\frac{f^{(n)}(a)}{n!}\right|^2r^{2n}.\quad∎
$$
:::

:::fix 교정
노트는 이 단계를 \(f(z)^2=f(z)\cdot f(z)\)로 적었다. 필요한 것은 \(f^2\)가 아니라 \(|f|^2=f\bar f\)이다.
:::
