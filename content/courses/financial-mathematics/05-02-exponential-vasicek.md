---
chapter: Chapter 5. Stochastic Differential Equations
title: 5.1 The Exponential Vasicek Model
---
:::ex 5.1.3 Exponential Vasicek model
Solve

$$
dr(t)=r(t)\big(\eta-a\ln r(t)\big)dt+\sigma r(t)\,dW(t),
$$

where \(\eta,\sigma\ge0\) and \(a>0\) are constants, and find \(\mathbb E[r(t)]\).
:::

:::proof Step 1. \(dz=-az\,dt+\sigma\,dW\)
With \(f(t,x)=e^{at}x\): \(f_t=ae^{at}x\), \(f_x=e^{at}\), \(f_{xx}=0\). By the Itô formula,

$$
d\big(e^{at}z(t)\big)=ae^{at}z\,dt+e^{at}dz=\sigma e^{at}\,dW(t),
$$

so

$$
z(t)=z(0)\,e^{-at}+\int_0^t\sigma e^{-a(t-s)}\,dW(s).
$$
:::

:::proof Step 2. \(dy=(\theta-ay)\,dt+\sigma\,dW\)
Put \(z=y-\theta/a\). Then \(dz=-az\,dt+\sigma\,dW\), and by Step 1,

$$
y(t)=y(0)\,e^{-at}+\frac\theta a\big(1-e^{-at}\big)+\int_0^t\sigma e^{-a(t-s)}\,dW(s).
$$
:::

:::proof Step 3. \(x=e^y\)
By the Itô formula and \((dy)^2=\sigma^2dt\),

$$
dx=e^y\,dy+\tfrac12e^y(dy)^2=x\big(\theta-a\ln x+\tfrac12\sigma^2\big)dt+\sigma x\,dW.
$$
:::

:::proof Step 4. solution and expectation
Take \(\theta=\eta-\sigma^2/2\). Then \(x\) solves the given SDE with \(x(0)=r(0)\), and

$$
r(t)=\exp\Big\{\ln r(0)\,e^{-at}+\frac\theta a\big(1-e^{-at}\big)+\sigma\int_0^te^{-a(t-s)}\,dW(s)\Big\}.
$$

By the Itô isometry, \(\sigma\int_0^te^{-a(t-s)}dW(s)\sim N\Big(0,\dfrac{\sigma^2}{2a}\big(1-e^{-2at}\big)\Big)\). Since \(\mathbb E[e^X]=e^{\alpha^2/2}\) for \(X\sim N(0,\alpha^2)\),

$$
\mathbb E[r(t)]=\exp\Big\{\ln r(0)\,e^{-at}+\frac\theta a\big(1-e^{-at}\big)+\frac{\sigma^2}{4a}\big(1-e^{-2at}\big)\Big\}.\quad∎
$$
:::

:::fix 교정
노트는 \(a\)가 nonnegative라고 했는데 \(\theta/a\)를 쓰므로 \(a>0\)이어야 한다. 또 Step 2의 적분 안 지수 \(e^{-(t-s)}\)는 \(e^{-a(t-s)}\)이다.
:::
