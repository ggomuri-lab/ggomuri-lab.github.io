---
chapter: Chapter 4. Itô Integral
title: 4.3 Gaussian Processes
---
:::def 4.3.1 Gaussian process
A **Gaussian process** \(X(t)\), \(t\ge0\), is a stochastic process such that for all times \(0<t_1<\dots<t_n\) the random vector \((X(t_1),\dots,X(t_n))\) has a multivariate normal distribution.
:::

:::note
The distribution of a Gaussian process is determined by the mean \(m(t)=\mathbb E[X(t)]\) and the covariance \(c(s,t)=\operatorname{Cov}(X(s),X(t))\), \(s,t\ge0\).
:::

:::ex Brownian motion is Gaussian
Show that \(W\) is a Gaussian process with \(m(t)=0\) and \(c(s,t)=s\wedge t\).
:::

:::proof
For \(0<t_1<\dots<t_n\) the increments \(W(t_1),W(t_2)-W(t_1),\dots,W(t_n)-W(t_{n-1})\) are independent normal variables, and \((W(t_1),\dots,W(t_n))\) is a linear image of them. \(\mathbb E[W(t)]=0\), and for \(0\le s\le t\),

$$
\operatorname{Cov}(W(s),W(t))=\mathbb E[W(s)W(t)]=\mathbb E[W(s)(W(t)-W(s))]+\mathbb E[W^2(s)]=s .
$$

Similarly it is \(t\) for \(t\le s\). Hence \(c(s,t)=s\wedge t\). ∎
:::
