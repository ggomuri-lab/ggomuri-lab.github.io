---
chapter: Chapter 4. Itô Integral
title: 4.1 Examples of Itô Integrals
---
:::ex 4.1.7 Covariance of two integrals
Let \(f,g\) be bounded, piecewise continuous (deterministic) functions, \(I(f)=\int_0^tf\,dW\), \(I(g)=\int_0^tg\,dW\). Show that \(\operatorname{Cov}(I(f),I(g))=\int_0^tfg\,ds\).
:::

:::proof
By the properties of the Itô integral,

$$
I(f)\sim N\Big(0,\int_0^tf^2ds\Big),\quad I(g)\sim N\Big(0,\int_0^tg^2ds\Big),\quad I(f+g)\sim N\Big(0,\int_0^t(f+g)^2ds\Big).
$$

On the one hand

$$
\operatorname{Var}(I(f+g))=\operatorname{Var}(I(f))+\operatorname{Var}(I(g))+2\operatorname{Cov}(I(f),I(g)),
$$

on the other hand, by the isometry,

$$
\operatorname{Var}(I(f+g))=\int_0^tf^2ds+\int_0^tg^2ds+2\int_0^tfg\,ds .
$$

Comparing the two gives the claim. ∎
:::

:::note 4.1.9 Deterministic integrands
For a deterministic \(f\in L^2(0,\infty)\), \(\int_0^\infty f(s)\,dW(s)\) is a normal random variable, so its mean and variance can be computed. Moreover

$$
\int_a^bf\,dW=\int\mathbf 1_{[a,b]}f\,dW,\qquad\int_a^bdW=W(b)-W(a).
$$
:::

:::fix 교정
노트에는 \(f\)의 조건이 없다. 정규분포라는 결론은 \(f\)가 deterministic(그리고 \(L^2\))일 때의 것이다.
:::

:::ex 4.1.12 The integral of W against itself
Let \(\mathcal F(t)=\sigma(W(s):0\le s\le t)\). Show that

$$
\int_0^TW(t)\,dW(t)=\tfrac12W^2(T)-\tfrac12T .
$$
:::

:::proof Step 1. approximation
\(\mathbb E\big[\int_0^TW^2ds\big]=\int_0^Ts\,ds=\frac{T^2}{2}<\infty\), so the integral is well defined. Let \(t_i=iT/n\) and

$$
\alpha_n(t):=\sum_{i=0}^{n-1}W(t_i)\,\mathbf 1_{[t_i,t_{i+1})}(t).
$$

\(\alpha_n\) is adapted: for \(t\in[t_i,t_{i+1})\), \(\alpha_n(t)=W(t_i)\) is \(\mathcal F(t_i)\)-measurable and \(\mathcal F(t_i)\subset\mathcal F(t)\). The key point is that it uses the **left** endpoint of each interval. By Fubini,

$$
\mathbb E\Big[\int_0^T|W(t)-\alpha_n(t)|^2dt\Big]=\sum_{i=0}^{n-1}\int_{t_i}^{t_{i+1}}(t-t_i)\,dt=\frac n2\cdot\frac{T^2}{n^2}\to0 .
$$
:::

:::proof Step 2. the limit
$$
I_n(T)=\sum_{i=0}^{n-1}W(t_i)\big(W(t_{i+1})-W(t_i)\big)=\frac12\sum_{i=0}^{n-1}\big(W^2(t_{i+1})-W^2(t_i)\big)-\frac12\sum_{i=0}^{n-1}\big(W(t_{i+1})-W(t_i)\big)^2 .
$$

The first sum is \(W^2(T)\), and the second tends to \(T\) in \(L^2\). By the isometry \(I_n(T)\to\int_0^TW\,dW\) in \(L^2(\Omega)\). ∎
:::

:::fix 교정
노트는 마지막 극한을 "\(L^2([0,T])\)에서"라고 적었다. 적분값의 수렴은 \(L^2(\Omega)\)에서이다.
:::

:::note Not a Riemann–Stieltjes integral
This example shows that the Itô integral differs from the Riemann–Stieltjes integral. If \(W\) were differentiable, we would have

$$
\int_0^TW\,dW=\int_0^TW(t)W'(t)\,dt=\tfrac12W^2(T).
$$

But Brownian motion is nowhere differentiable. Also \(\frac12W^2(t)-\frac12t\) is a martingale, since for \(s\le t\),

$$
\mathbb E\big[\tfrac12W^2(t)-\tfrac12W^2(s)-\tfrac12t+\tfrac12s\mid\mathcal F(s)\big]=\tfrac12(t-s)-\tfrac12(t-s)=0 .
$$

Why the Itô integral in finance? If \(\alpha(t)\) is the position in an asset and \([0,T]\) the trading period, the position is decided at the **start** of each trading interval.
:::

:::ex 4.1.14 An exponential moment
For \(\beta<1/T\), show that \(\mathbb E\Big[\exp\Big(\beta\int_0^TW\,dW\Big)\Big]=\dfrac{e^{-\beta T/2}}{\sqrt{1-\beta T}}\).
:::

:::proof
$$
\mathbb E\Big[\exp\Big(\beta\int_0^TW\,dW\Big)\Big]=e^{-\beta T/2}\,\mathbb E\big[e^{\beta W^2(T)/2}\big]=\frac{e^{-\beta T/2}}{\sqrt{2\pi T}}\int_{\mathbb R}e^{-\frac12\left(\frac1T-\beta\right)x^2}dx=\frac{e^{-\beta T/2}}{\sqrt{1-\beta T}}.\quad∎
$$
:::
