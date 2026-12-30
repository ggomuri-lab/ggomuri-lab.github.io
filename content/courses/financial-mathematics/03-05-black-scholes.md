---
chapter: Chapter 3. Brownian Motion
title: 3.2 Geometric Brownian Motion and the Call Price
---
Geometric Brownian motion is one of the processes used in financial mathematics to reflect the statistical properties of an underlying asset such as a stock price: the future price is uncertain, the price moves continuously and is lognormally distributed, and the (log) return is normally distributed.

:::ex 3.2.18 The price of a European call
Let \(S(t)=S(0)\,e^{\sigma W(t)+(r-\frac12\sigma^2)t}\). Compute the expected payoff of a call option with strike \(K\) and maturity \(T\), discounted at the risk-free rate \(r\):

$$
e^{-rT}\,\mathbb E\big[(S(T)-K)^+\big].
$$
:::

:::thm Black–Scholes formula
With

$$
d_\pm=\frac{1}{\sigma\sqrt T}\Big[\ln\frac{S(0)}{K}+\Big(r\pm\frac{\sigma^2}{2}\Big)T\Big],
$$

$$
\mathbb E\big[e^{-rT}(S(T)-K)^+\big]=S(0)\,N(d_+)-Ke^{-rT}N(d_-).
$$
:::

:::proof Step 1. the exercise region
\(S(T)>K\) iff

$$
W(T)>x_0:=\frac1\sigma\Big[\ln\frac{K}{S(0)}-\Big(r-\tfrac12\sigma^2\Big)T\Big].
$$

Hence

$$
e^{-rT}\mathbb E[(S(T)-K)^+]=e^{-rT}\int_{x_0}^{\infty}\Big(S(0)e^{\sigma x+(r-\frac12\sigma^2)T}-K\Big)\frac{e^{-x^2/2T}}{\sqrt{2\pi T}}\,dx .
$$
:::

:::proof Step 2. change of variables
Put \(x=\sqrt T\,y\). Completing the square,

$$
e^{-rT}\mathbb E[(S(T)-K)^+]=S(0)\int_{x_0/\sqrt T}^{\infty}\frac{e^{-\frac12(y-\sigma\sqrt T)^2}}{\sqrt{2\pi}}\,dy-Ke^{-rT}\int_{x_0/\sqrt T}^{\infty}\frac{e^{-y^2/2}}{\sqrt{2\pi}}\,dy .
$$

In the first integral put \(z=y-\sigma\sqrt T\). Since \(\int_{-x}^{\infty}\phi=N(x)\), and \(-x_0/\sqrt T=d_-\), \(-x_0/\sqrt T+\sigma\sqrt T=d_+\), the formula follows. ∎
:::

:::fix 교정
노트는 \(K\)를 spot price라고 적었는데 strike price이다. 또 \(x_0\)의 첫 식에는 \(\frac1\sigma\)이 뒤 항 \((r-\frac12\sigma^2)T\)에 곱해져 있지 않다.
:::
