---
chapter: Chapter 4. Itô Integral
title: Exercise: Forward Price, and Kolmogorov's Extension Theorem
---
:::ex Exercise 7: the forward price
Let the stock price follow the geometric Brownian motion \(dS(t)=\mu S\,dt+\sigma S\,dW(t)\). For a non-dividend stock the forward price at time \(t\) is \(F(t)=S(t)e^{r(T-t)}\). Show that

$$
dF(t)=(\mu-r)F(t)\,dt+\sigma F(t)\,dW(t),
$$

that is, the forward price is also a geometric Brownian motion.
:::

:::proof
Let \(f(t,s)=se^{r(T-t)}\). Then \(f_t=-rse^{r(T-t)}\), \(f_s=e^{r(T-t)}\), \(f_{ss}=0\). By the Itô–Doeblin formula,

$$
dF=-rSe^{r(T-t)}\,dt+e^{r(T-t)}\,dS=(\mu-r)F\,dt+\sigma F\,dW.\quad∎
$$
:::

:::thm Kolmogorov's extension theorem
Let \(\mu_n\) be probability measures on \((\mathbb R^n,\mathcal B(\mathbb R^n))\) which are **consistent**:

$$
\mu_{n+1}\big((a_1,b_1]\times\cdots\times(a_n,b_n]\times\mathbb R\big)=\mu_n\big((a_1,b_1]\times\cdots\times(a_n,b_n]\big).
$$

Then there is a unique probability measure \(\mathbb P\) on \((\mathbb R^{\mathbb N},\mathcal B(\mathbb R^{\mathbb N}))\) with

$$
\mathbb P\big(\omega:\omega_i\in(a_i,b_i],\ 1\le i\le n\big)=\mu_n\big((a_1,b_1]\times\cdots\times(a_n,b_n]\big).
$$
:::

:::fix 교정
노트는 \(\mathbb P\)가 \((\mathbb R^n,\mathcal B(\mathbb R^n))\) 위의 measure라고 적었는데 무한 곱공간 \(\mathbb R^{\mathbb N}\) 위의 measure이다.
:::
