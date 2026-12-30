---
chapter: Chapter 4. Itô Integral
title: 4.2 Itô Processes
---
:::def 4.2.1 Itô process
A stochastic process \(X\) is an **Itô process** if for all \(t\le T\)

$$
X(t)=X(0)+\int_0^t\beta(s)\,ds+\int_0^t\alpha(s)\,dW(s),
$$

where \(\alpha,\beta\) are processes adapted to \(\mathcal F(t)\) and \(X(0)\) is \(\mathcal F(0)\)-measurable.
:::

In differential notation,

$$
dX(t)=\beta(t)\,dt+\alpha(t)\,dW(t),\qquad t\le T .
$$

This is a formal representation of the integral equation. It helps the intuition for Itô calculus: the differential of a process is its forward increment over an interval of length \(dt\),

$$
X(t+dt)-X(t)=\beta(t)\,dt+\alpha(t)\,\big(W(t+dt)-W(t)\big).
$$

Models of Itô processes usually start from the differential form.

:::ex The Black–Scholes model
Let \(\{S(t),0\le t\le T\}\) be a stock price. The return from holding one share over \([t,t+dt]\) is \(\dfrac{S(t+dt)-S(t)}{S(t)}\). Model it by

$$
\frac{dS(t)}{S(t)}=\alpha(t)\,dt+\sigma(t)\,dW(t),
$$

where \(\sigma\), the volatility, is adapted to \(\mathcal F(t)\).
:::

:::proof
Given \(\mathcal F(t)\), \(\sigma(t)\,(W(t+dt)-W(t))\) is \(N(0,\sigma^2(t)\,dt)\), and since the increment is independent of \(\mathcal F(t)\),

$$
\mathbb E\big[\sigma(t)\big(W(t+dt)-W(t)\big)\mid\mathcal F(t)\big]=\sigma(t)\,\mathbb E\big[W(t+dt)-W(t)\big]=0 .
$$

The model is therefore \(dS(t)=\alpha(t)S(t)\,dt+\sigma(t)S(t)\,dW(t)\), that is,

$$
S(t)=S(0)+\int_0^t\alpha(s)S(s)\,ds+\int_0^t\sigma(s)S(s)\,dW(s).
$$

This is an important example of a stochastic differential equation (SDE).
:::

:::fix 교정
노트는 \(\sigma(t)\,dW(t)\sim N(0,\sigma^2(t)dt)\)라고 적었다. \(\sigma(t)\)가 random이면 이 분포는 \(\mathcal F(t)\)를 **조건으로 한** 분포이다.
:::

:::note What quadratic variation means
Following the definition of the integral as a limit of sums,

$$
\int_0^t\big(dW(s)\big)^2=\lim_{n\to\infty}\sum_{i=0}^{n-1}\big[W(t_{i+1})-W(t_i)\big]^2 .
$$

The right side is the quadratic variation of Brownian motion, so

$$
\int_0^t\big(dW(s)\big)^2=[W,W](t)=t .
$$
:::
