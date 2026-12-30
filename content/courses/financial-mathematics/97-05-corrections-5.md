---
chapter: Review Notes
title: Corrections in Chapter 5
---
:::fix 5.1 The Exponential Vasicek Model
노트는 \(a\)가 nonnegative라고 했는데 \(\theta/a\)를 쓰므로 \(a>0\)이어야 한다. 또 Step 2의 적분 안 지수 \(e^{-(t-s)}\)는 \(e^{-a(t-s)}\)이다.
:::

:::fix 5.1 Ornstein–Uhlenbeck Process and Stochastic Representation
노트의 마지막 식은 \(b-e^{t}(b-X(0))\)로 적혀 있는데 \(e^{-t}\)이다. \(e^t\)라면 평균회귀가 아니라 발산한다.
:::

:::fix 5.1 Ornstein–Uhlenbeck Process and Stochastic Representation
노트의 마지막 식은 \(u(T,T(x))\), \(X(t)=t\)로 적혀 있다. \(u(T,X(T))\), \(X(t)=x\)이다.
:::

:::fix 5.2 Portfolio Process and Wealth Equation
노트의 적분형에는 초기값 \(X_0\)이 빠져 있다.
:::

:::fix 5.2 The Initial Capital of a Hedge
\(dW\) 항만 남는 것에서 바로 martingale은 아니고 local martingale이다. martingale이 되려면 integrand의 적분가능 조건이 필요하다.
:::

:::fix 5.3 Option Pricing: the Black–Scholes PDE
노트의 적분식 \(e^{-rt}u(t,\tilde S(t))=\int_0^t\cdots dW\)에는 초기값 \(u(0,\tilde S(0))\)이 빠져 있다.
:::

:::fix 5.3 The Black–Scholes–Merton Formula
노트의 \(d_\pm\)에는 \(\ln\frac Kx\)로 적혀 있는데 \(\ln\frac xK\)이다. 치환 뒤의 \(e^{-z^2}\)는 \(e^{-z^2/2}\)이다. 요약의 \(dS=rS\,dt+\sigma S\,dW\)는 risk-neutral measure에서의 식이다.
:::
