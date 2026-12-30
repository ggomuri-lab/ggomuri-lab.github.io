---
chapter: Chapter 3. Brownian Motion
title: 3.2 Markov Processes
---
:::def 3.2.13 Markov process
Let \(\{X(t)\}\) be adapted to \(\{\mathcal F(t)\}\). It is a **Markov process** if for all \(0\le s\le t\le T\) and every bounded Borel function \(f\) there is a Borel function \(g\) with

$$
\mathbb E[f(X(t))\mid\mathcal F(s)]=g(X(s)).
$$
:::

:::note Recall: independence lemma
If \(Y\) is independent of \(\mathcal G\) and \(X\) is \(\mathcal G\)-measurable, then \(\mathbb E[f(X,Y)\mid\mathcal G]=g(X)\) with \(g(x)=\mathbb E[f(x,Y)]\).
:::

:::ex 3.2.14 Brownian motion is Markov
:::

:::proof
By the independence lemma,

$$
\mathbb E[f(W(t))\mid\mathcal F(s)]=\mathbb E\big[f(W(t)-W(s)+W(s))\mid\mathcal F(s)\big]=g(W(s)),
$$

where, since \(W(t)-W(s)\sim N(0,t-s)\),

$$
g(x)=\mathbb E[f(x+W(t)-W(s))]=\int_{-\infty}^{\infty}f(z)\,\frac{1}{\sqrt{2\pi(t-s)}}\,e^{-\frac{(z-x)^2}{2(t-s)}}\,dz.\quad∎
$$
:::

:::ex 3.2.15 Brownian motion with drift
Show that \(X(t)=\mu t+W(t)\) is Markov.
:::

:::proof
Write \(X(t)=X(s)+\big[\mu(t-s)+W(t)-W(s)\big]\). Here \(X(s)\) is \(\mathcal F(s)\)-measurable and the bracket is independent of \(\mathcal F(s)\), with distribution \(N(\mu(t-s),t-s)\). So \(\mathbb E[f(X(t))\mid\mathcal F(s)]=g(X(s))\), where

$$
g(x)=\int_{-\infty}^{\infty}f(z)\,\frac{1}{\sqrt{2\pi(t-s)}}\,e^{-\frac{(z-x-\mu(t-s))^2}{2(t-s)}}\,dz.\quad∎
$$
:::

:::ex 3.2.16 The Black–Scholes stock price is Markov
The risk-neutral Black–Scholes model is

$$
S(t)=S(0)\exp\Big\{\sigma W(t)+\big(r-\tfrac12\sigma^2\big)t\Big\}.
$$

Let \(S\) be the price of the underlying and \(C(S)\) the payoff function of a **contingent claim**: a contract defined as a function of the payment of an underlying financial asset. Show that \(\mathbb E[C(S(T))\mid\mathcal F(t)]=g(S(t))\).
:::

:::proof
We have

$$
S(T)=S(t)\exp\Big\{\sigma\big(W(T)-W(t)\big)+\big(r-\tfrac12\sigma^2\big)(T-t)\Big\}.
$$

\(W(T)-W(t)\) is independent of \(\mathcal F(t)\) and \(S(t)\) is \(\mathcal F(t)\)-measurable. By the independence lemma the claim holds with

$$
g(x)=\int_{-\infty}^{\infty}C\Big(xe^{\sigma y+(r-\frac12\sigma^2)(T-t)}\Big)\frac{1}{\sqrt{2\pi(T-t)}}\,e^{-\frac{y^2}{2(T-t)}}\,dy .
$$

So \(S(t)\) is a Markov process. ∎
:::
