---
chapter: Chapter 4. Itô Integral
title: 4.1 The Itô Integral of a Simple Process
---
A Brownian motion \(W\) is continuous in \(t\), so for each \(\omega\) the Riemann integral

$$
I(\omega)=\int_0^1W(s)(\omega)\,ds
$$

exists, and \(I\) is a random variable. But \(W\) is nowhere differentiable, so the fundamental theorem of calculus cannot be used for integrals against \(W\). Our goal is to define

$$
\int_0^t\alpha(s)\,dW(s)
$$

for stochastic processes \(\alpha\).

:::def Simple process
\(\{\alpha(t)\}_{t\ge0}\) is a **simple process** if

$$
\alpha(t)(\omega)=\sum_{i=0}^{M-1}\alpha_i(\omega)\,\mathbf 1_{[t_i,t_{i+1})}(t)+\alpha_M(\omega)\,\mathbf 1_{[t_M,\infty)}(t),
$$

where \(0=t_0<t_1<\dots<t_M\) is a partition and \(\alpha_0,\dots,\alpha_M\) are random variables.
:::

For each \(\omega\), \(t\mapsto\alpha(t)(\omega)\) is piecewise constant, so the integral can be defined as a Stieltjes integral. Write \(x\wedge y=\min\{x,y\}\).

:::def 4.1.2 Itô integral of a simple process
With \(t_{M+1}=\infty\),

$$
\int_0^t\alpha(s)\,dW(s):=\sum_{i=0}^{M}\alpha(t_i)\big[W(t_{i+1}\wedge t)-W(t_i\wedge t)\big].
$$
:::

:::fix 교정
노트의 구간은 \([t_i,t_{i-1})\)로 적혀 있는데 \([t_i,t_{i+1})\)이다.
:::

:::note Intuition: betting
Fix \(0=t_0<t_1<\dots<t_M\) and think of betting on the increments \(\Delta W_i\). For \(t_i\le s\le t_{i+1}\), if at time \(t_i\) we bet the amount \(\alpha(t_i)\) on \(W(s)-W(t_i)\), the result is \(\alpha(t_i)[W(s)-W(t_i)]\). So for \(t_k\le t\le t_{k+1}\),

$$
I(t)=\int_0^t\alpha(s)\,dW(s)=\sum_{i=0}^{k-1}\alpha(t_i)\big[W(t_{i+1})-W(t_i)\big]+\alpha(t_k)\big(W(t)-W(t_k)\big).
$$

The integral is the total gain or loss from the bets up to time \(t\): the total profit obtainable by betting on the increments of Brownian motion.
:::

:::note Adapted integrands
Let \(\mathcal F(t)\) be a filtration for \(W\) (the information available at time \(t\)), and \(\alpha(t)\) a simple process describing the betting strategy, with \(\alpha(t_i)\) \(\mathcal F(t_i)\)-measurable. For \(t_i\le t<t_{i+1}\), \(\alpha(t)=\alpha(t_i)\) is \(\mathcal F(t_i)\)-measurable, and \(\mathcal F(t_i)\subset\mathcal F(t)\), so \(\alpha(t)\) is \(\mathcal F(t)\)-measurable. That is, in the stochastic integral we consider **adapted** \(\alpha\).
:::
