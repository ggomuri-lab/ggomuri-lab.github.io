---
chapter: Chapter 3. Brownian Motion
title: 3.2 Brownian Motion
---
:::def 3.2.1 Stochastic process and filtration
(1) A **stochastic process** is a family of random variables \(X(t)(\omega)\) on \(\Omega\). A **continuous-time stochastic process** on \([0,T]\) is \(\{X(t)(\omega):0\le t\le T\}\) on \((\Omega,\mathcal F,\mathbb P)\). It is a function of two variables: for fixed \(t\) it is a random variable, and for fixed \(\omega\) it is a function of \(t\), called the **sample path**.

(2) A family \(\{\mathcal F(t):0\le t\le T\}\) of sub-\(\sigma\)-algebras of \(\mathcal F\) is a **filtration** if \(\mathcal F(s)\subset\mathcal F(t)\subset\mathcal F\) for all \(s\le t\). For a process \(X\),

$$
\mathcal F^X(t):=\sigma(X(s),\,s\le t)
$$

is the smallest \(\sigma\)-algebra containing \(\{\omega:X(s)(\omega)\le a\}\), \(s\le t\), \(a\in\mathbb R\).
:::

:::def 3.2.2 Adapted
If \(X(t)\) is \(\mathcal F(t)\)-measurable for all \(0\le t\le T\), then \(X\) is **adapted** to \(\{\mathcal F(t)\}\). That is, for \(s\le t\) the value \(X(s)(\omega)\) can be known from the information in \(\mathcal F(t)\).
:::

:::def 3.2.3 Martingale (continuous time)
\(X\) is a **martingale** with respect to \(\{\mathcal F(t)\}_{0\le t\le T}\) if

1. \(X(t)\in L^1(\Omega)\) for all \(t\),
2. \(X\) is adapted to \(\{\mathcal F(t)\}\),
3. \(\mathbb E[X(t)\mid\mathcal F(s)]=X(s)\) for all \(0\le s\le t\le T\).
:::

:::def 3.2.4 Brownian motion
A process \(\{W(t)\}_{0\le t<\infty}\) is a **Brownian motion** if

1. \(W(0)=0\),
2. \(t\mapsto W(t)(\omega)\) is continuous,
3. \(W(t+s)-W(t)\sim N(0,s)\) for \(t\ge0\), \(s>0\),
4. (independent increments) \(W(t+s)-W(t)\) is independent of \(\mathcal F^W(t)\); that is, for \(0\le t_1<t_2<\dots<t_n\), the variables \(W(t_1),\,W(t_2)-W(t_1),\dots,W(t_n)-W(t_{n-1})\) are independent.

In particular \(W(t)-W(s)\sim N(0,t-s)\) for \(0\le s\le t\).
:::

:::def 3.2.5 Filtration for a Brownian motion
A **filtration for the Brownian motion** \(W\) is a filtration \(\mathcal F(t)\), \(t\ge0\), such that

1. \(W\) is adapted to \(\mathcal F(t)\),
2. \(W(t+s)-W(t)\) is independent of \(\mathcal F(t)\).
:::

:::ex Later increments
Show that for \(0\le t<u_1<u_2\), \(W(u_2)-W(u_1)\) is independent of \(\mathcal F(t)\).
:::

:::proof
By the definition, with \(s=u_2-u_1\), \(W(u_1+s)-W(u_1)\) is independent of \(\mathcal F(u_1)\). Since \(\mathcal F(t)\subset\mathcal F(u_1)\), it is independent of \(\mathcal F(t)\). ∎
:::
