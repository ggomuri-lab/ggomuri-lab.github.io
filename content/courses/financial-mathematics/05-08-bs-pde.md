---
chapter: Chapter 5. Stochastic Differential Equations
title: 5.3 Option Pricing: the Black–Scholes PDE
---
Let \(dS(t)=\alpha S\,dt+\sigma S\,dW\) with deterministic constants \(\alpha,\sigma\), and let \(H\) be a given function. Goal: for \(0\le t\le T\), find the price of the contingent claim with payoff \(H(S(T))\). For a European call, \(H(x)=(x-K)^+\) with strike \(K\).

:::note Assumptions
1. There is a continuous \(u(t,x)\) with \(u_t,u_x,u_{xx}\) such that the price of the claim at time \(t\) is \(u(t,S(t))\): it depends only on the current price of the underlying.
2. There is a portfolio \(\Delta(t)\) with initial wealth \(X_0\) such that \(X_\Delta(t)=u(t,S(t))\) for \(t\le T\).
:::

:::proof Step 1. the PDE
By assumption 2, \(dX_\Delta=du(t,S(t))\). On one side

$$
dX_\Delta=\big[rX_\Delta+(\alpha-r)\Delta S\big]dt+\Delta\sigma S\,dW,
$$

on the other, by the Itô formula,

$$
du=\Big[u_t+\alpha Su_s+\tfrac12\sigma^2S^2u_{ss}\Big]dt+\sigma Su_s\,dW .
$$

Matching the \(dW\) terms gives \(\Delta(t)=u_s(t,S(t))\). Matching the \(dt\) terms,

$$
u_t+rSu_s+\tfrac12\sigma^2S^2u_{ss}-ru=0 .
$$

Since \(S(t)>0\) a.s., for all \(x>0\) and \(0\le t\le T\),

$$
u_t-ru+rxu_x+\tfrac12\sigma^2x^2u_{xx}=0,\qquad u(T,x)=H(x).
$$

This is the **Black–Scholes PDE**. It does not involve \(\alpha\): the price depends only on \(S(t)\), \(t\), \(\sigma\) and \(r\).
:::

:::proof Step 2. solving the PDE with an SDE
Consider \(d\tilde S=r\tilde S\,dt+\sigma\tilde S\,dW\), so \(\tilde S(t)=\tilde S(0)\,e^{\sigma W(t)+(r-\frac12\sigma^2)t}\). By the Itô formula and the PDE,

$$
d\big[e^{-rt}u(t,\tilde S)\big]=e^{-rt}\Big(-ru+u_t+r\tilde Su_s+\tfrac12\sigma^2\tilde S^2u_{ss}\Big)dt+\sigma e^{-rt}\tilde Su_s\,dW=\sigma e^{-rt}\tilde Su_s\,dW .
$$

Assume \(\mathbb E\big[\int_0^T\sigma^2e^{-2rs}\tilde S^2u_s^2\,ds\big]<\infty\). Then \(e^{-rt}u(t,\tilde S(t))\) is a martingale, so

$$
e^{-rt}u(t,\tilde S(t))=\mathbb E\big[e^{-rT}H(\tilde S(T))\mid\mathcal F(t)\big],
$$

that is,

$$
u(t,\tilde S(t))=e^{-r(T-t)}\,\mathbb E\big[H(\tilde S(T))\mid\mathcal F(t)\big].
$$

This is the **stochastic representation** of the solution of the Black–Scholes PDE.
:::

:::fix 교정
노트의 적분식 \(e^{-rt}u(t,\tilde S(t))=\int_0^t\cdots dW\)에는 초기값 \(u(0,\tilde S(0))\)이 빠져 있다.
:::
