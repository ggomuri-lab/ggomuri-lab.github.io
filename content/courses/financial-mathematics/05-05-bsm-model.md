---
chapter: Chapter 5. Stochastic Differential Equations
title: 5.2 The Black–Scholes–Merton Price Model
---
The price of a derivative is determined by the price of the underlying. So the first step is to model the underlying as a stochastic process. With the continuously compounded interest rate \(r\) and the price process \(S(t)\) of a risky asset, we build a continuous model with a risk-free money market account. Let \(M(t)\) be the value at time \(t\) of 1 dollar deposited at time \(0\):

$$
M(t):=e^{rt},\qquad M(0)=1 .
$$

:::note Convention
\((\Omega,\mathcal F,\mathbb P)\) is the sample space for the risky asset, \(W(t)\) a Brownian motion, \(\mathcal F(t)\) a filtration for \(W\), \(\alpha(t)\) (drift) and \(\sigma(t)\) (diffusion) adapted processes.
:::

The price of the risky asset satisfies \(dS=\alpha(t)S\,dt+\sigma(t)S\,dW\), whose solution is

$$
S(t)=S(0)\exp\Big\{\int_0^t\sigma(s)\,dW(s)+\int_0^t\big(\alpha(s)-\tfrac12\sigma^2(s)\big)ds\Big\}.
$$

For constant \(\alpha,\sigma\): \(S(t)=S(0)\,e^{\sigma W(t)+(\alpha-\frac12\sigma^2)t}\). Then for \(s\le t\)

$$
\frac{S(t)}{S(s)}=e^{\sigma[W(t)-W(s)]+(\alpha-\frac12\sigma^2)(t-s)},
$$

the gross return over \([s,t]\). Since \(W(t)-W(s)\) is independent of \(\mathcal F(s)\), it is independent of \(S(s)\).

:::ex 5.2.1 The probability of finishing above K
Let \(S(t):=S(0)e^{\sigma W(t)+\nu t}\) and \(\tau=T-t\). Show that

$$
\mathbb P\big(S(T)>K\mid S(t)=x\big)=N\Big(\frac{\ln(x/K)+\nu\tau}{\sigma\sqrt\tau}\Big).
$$
:::

:::proof
\(S(T)=S(t)\,e^{\sigma(W(T)-W(t))+\nu\tau}\), and the increment is independent of \(S(t)\). So

$$
\mathbb P(S(T)>K\mid S(t)=x)=\mathbb P\big(xe^{\sigma(W(T)-W(t))+\nu\tau}>K\big)=\mathbb P\Big(W(T)-W(t)>\frac1\sigma\ln\frac{Ke^{-\nu\tau}}{x}\Big).
$$

Since \(-(W(T)-W(t))/\sqrt\tau\sim N(0,1)\), this is

$$
N\Big(-\frac{1}{\sigma\sqrt\tau}\ln\frac{Ke^{-\nu\tau}}{x}\Big)=N\Big(\frac{\ln(x/K)+\nu\tau}{\sigma\sqrt\tau}\Big).\quad∎
$$
:::
