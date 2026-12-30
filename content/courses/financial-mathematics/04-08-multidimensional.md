---
chapter: Chapter 4. Itô Integral
title: 4.2 Multi-dimensional Itô Processes
---
:::ex Back to the integral of W
Use the Itô–Doeblin formula to compute \(\int_0^TW_t\,dW_t\).
:::

:::proof
If \(W_t\) were an ordinary variable the answer would be \(\frac12W_T^2\), so take \(f(t,x)=\frac12x^2\). Then \(f_t=0\) and

$$
df(t,W_t)=W_t\,dW_t+\tfrac12dt .
$$

Integrating, \(\frac12W_T^2=\int_0^TW_t\,dW_t+\frac12T\), that is,

$$
\int_0^TW_t\,dW_t=\tfrac12\big(W_T^2-T\big).\quad∎
$$
:::

:::def Multi-dimensional Brownian motion
A **\(d\)-dimensional Brownian motion** is a process \(W(t)=(W_1(t),\dots,W_d(t))\) such that each \(W_i\) is a one-dimensional Brownian motion, and \(W_i\), \(W_j\) are independent for \(i\ne j\). A filtration \(\mathcal F(t)\) for \(W\) is one with \(W(t)-W(s)\) independent of \(\mathcal F(s)\) for \(0\le s<t\).
:::

:::def Multi-dimensional Itô process
Let \(\mathcal F(t):=\sigma(W(s):s\le t)\), let \(\beta,\alpha_1,\dots,\alpha_d\) be adapted, and \(\mathbb P\big(\int_0^t\alpha_i^2(s)\,ds<\infty\big)=1\). Then

$$
X(t):=X(0)+\int_0^t\beta(s)\,ds+\sum_{i=1}^{d}\int_0^t\alpha_i(s)\,dW_i(s),
$$

in differential form \(dX=\beta\,dt+\sum_i\alpha_i\,dW_i\), is a **multi-dimensional Itô process**.
:::

:::thm 4.2.9 Cross variation
If \(W_i\) and \(W_j\) are independent, their cross variation is \(0\): \(dW_i(t)\,dW_j(t)=0\) for \(i\ne j\).
:::

:::proof
For a partition \(\Pi\) of \([0,T]\) let the sampled cross variation be

$$
C_\Pi:=\sum_{k=0}^{n-1}\big[W_i(t_{k+1})-W_i(t_k)\big]\big[W_j(t_{k+1})-W_j(t_k)\big].
$$

The two factors are independent with mean zero, so \(\mathbb E[C_\Pi]=0\). In \(C_\Pi^2\) the mixed terms also have mean zero, hence

$$
\operatorname{Var}(C_\Pi)=\mathbb E[C_\Pi^2]=\sum_{k=0}^{n-1}(t_{k+1}-t_k)^2\le\|\Pi\|\,T\to0 .
$$

So \(C_\Pi\to0\) in \(L^2\). ∎
:::

:::note Products of differentials
Let \(dX=\beta\,dt+\sum_i\alpha_i\,dW_i\) and \(dY=\gamma\,dt+\sum_i\delta_i\,dW_i\). Using \((dt)^2=0\), \(dt\,dW_i=0\), \((dW_i)^2=dt\), \(dW_i\,dW_j=0\) \((i\ne j)\),

$$
(dX)^2=\Big(\sum_{i=1}^d\alpha_i^2\Big)dt,\qquad(dY)^2=\Big(\sum_{i=1}^d\delta_i^2\Big)dt,\qquad dX\,dY=\Big(\sum_{i=1}^d\alpha_i\delta_i\Big)dt .
$$
:::

:::fix 교정
노트는 \((dX)^2=\big(\sum\alpha_i\big)^2dt\)라고 적었다. \(i\ne j\)인 교차항은 \(0\)이므로 \(\sum\alpha_i^2\,dt\)이다.
:::

:::thm 4.2.10 Two-dimensional Itô formula
For \(f(x,y)\in C^2\),

$$
df(X,Y)=f_x\,dX+f_y\,dY+\tfrac12f_{xx}\,(dX)^2+\tfrac12f_{yy}\,(dY)^2+f_{xy}\,dX\,dY .
$$
:::
