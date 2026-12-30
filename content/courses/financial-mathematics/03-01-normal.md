---
chapter: Chapter 3. Brownian Motion
title: 3.1 Normal Random Variables
---
:::def Normal random variables
Let \(\phi(t)=\dfrac{1}{\sqrt{2\pi}}e^{-t^2/2}\). If \(Z\) has density \(\phi\), it is a **standard normal** random variable, \(Z\sim N(0,1)\). If \(X\) has density

$$
\frac{1}{\sigma\sqrt{2\pi}}\,e^{-\frac{(x-\mu)^2}{2\sigma^2}},
$$

it is a **normal** random variable, \(X\sim N(\mu,\sigma^2)\).

The **cumulative distribution function** of \(Z\) is

$$
N(x):=\mathbb P(Z\le x)=\int_{-\infty}^{x}\frac{1}{\sqrt{2\pi}}e^{-t^2/2}\,dt .
$$

If \(Z\sim N(0,1)\), then \(\sigma Z+\mu\sim N(\mu,\sigma^2)\). Also \(N(x)+N(-x)=1\).
:::

:::ex Two expectations
Let \(Z\sim N(0,1)\) and \(a,b,c>0\). Then

$$
\mathbb E\big[(e^Z-c)^+\big]=e^{1/2}N(1-\ln c)-c\,N(-\ln c),
$$

$$
\mathbb E\big[(ae^{bZ}-c)^+\big]=a\,e^{b^2/2}N\Big(b+\frac1b\ln\frac ac\Big)-c\,N\Big(\frac1b\ln\frac ac\Big).
$$

Here \(x^+=\frac12(|x|+x)\).
:::

:::proof 보충 풀이
\(ae^{bz}>c\) iff \(z>-d\), where \(d=\frac1b\ln\frac ac\). So

$$
\mathbb E\big[(ae^{bZ}-c)^+\big]=a\int_{-d}^{\infty}e^{bz}\phi(z)\,dz-c\,\mathbb P(Z>-d).
$$

Since \(e^{bz}\phi(z)=e^{b^2/2}\phi(z-b)\), the first integral is \(e^{b^2/2}\,\mathbb P(Z>-d-b)=e^{b^2/2}N(d+b)\), and \(\mathbb P(Z>-d)=N(d)\). The first formula is the case \(a=b=1\). ∎
:::

:::fix 교정
노트의 두 번째 식은 \(ae^{Z}\)와 \(\ln\frac bc\)로 적혀 있다. 우변에 \(b\)가 나타나려면 \(ae^{bZ}\)이어야 하고, 로그 안은 \(\frac ac\)이다. 노트에 풀이는 없어 덧붙였다.
:::

:::def 3.1.3 Moment generating function
The **moment generating function** and the **characteristic function** of \(X\) are

$$
M_X(t):=\mathbb E[e^{tX}],\qquad\varphi_X(t):=\mathbb E[e^{itX}]\qquad(t\in\mathbb R).
$$

The characteristic function always exists, but the MGF need not.
:::

:::note MGF of a normal variable
For \(Z\sim N(0,1)\),

$$
M_Z(t)=\frac{1}{\sqrt{2\pi}}\int_{\mathbb R}e^{tz}e^{-z^2/2}\,dz=\frac{e^{t^2/2}}{\sqrt{2\pi}}\int_{\mathbb R}e^{-(z-t)^2/2}\,dz=e^{t^2/2}.
$$

For \(Y=\sigma Z+\mu\sim N(\mu,\sigma^2)\),

$$
M_Y(t)=e^{t\mu}\,\mathbb E[e^{t\sigma Z}]=e^{t\mu+t^2\sigma^2/2}.
$$
:::

:::thm 3.1.4
If two random variables have the same MGF, finite on a neighborhood of \(0\), then they have the same distribution.
:::

:::fix 교정
노트에는 "MGF가 같으면"이라고만 되어 있다. MGF가 \(0\)의 근방에서 유한해야 한다.
:::

:::ex 3.1.8 The exponential of a normal variable
Let \(X\sim N(\mu,\sigma^2)\) and \(Y:=e^X\). Find \(\mathbb E[Y]\), \(\operatorname{Var}(Y)\) and the density of \(Y\).
:::

:::proof
\(\mathbb E[Y]=M_X(1)=e^{\mu+\sigma^2/2}\), and

$$
\operatorname{Var}(Y)=\mathbb E[e^{2X}]-(\mathbb E[Y])^2=e^{2\mu+2\sigma^2}-e^{2\mu+\sigma^2}=e^{2\mu+\sigma^2}\big(e^{\sigma^2}-1\big).
$$

If \(y\le0\), \(F_Y(y)=\mathbb P(e^X\le y)=0\). If \(y>0\),

$$
F_Y(y)=\mathbb P(X\le\ln y)=\frac{1}{\sigma\sqrt{2\pi}}\int_{-\infty}^{\ln y}e^{-\frac{(x-\mu)^2}{2\sigma^2}}\,dx,
$$

so

$$
f_Y(y)=F_Y'(y)=\frac{1}{\sigma y\sqrt{2\pi}}\,e^{-\frac{(\ln y-\mu)^2}{2\sigma^2}}.
$$
:::

:::def 3.1.9 Lognormal distribution
If \(\ln Y\sim N(\mu,\sigma^2)\), then \(Y\) has the **lognormal distribution**; equivalently \(Y=e^X\) with \(X\sim N(\mu,\sigma^2)\).
:::
