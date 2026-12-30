---
chapter: Chapter 4. Itô Integral
title: 4.2 The Itô–Doeblin Formula
---
:::note The multiplication table in differential form
The previous result reads \((dW(t))^2=dt\). From Chapter 3 we also have

$$
\lim_{n\to\infty}\sum_{i=0}^{n-1}(t_{i+1}-t_i)^2=0,\qquad\lim_{n\to\infty}\sum_{i=0}^{n-1}(t_{i+1}-t_i)\big(W(t_{i+1})-W(t_i)\big)=0 .
$$

So \((dt)^2=0\) and \(dt\,dW(t)=0\). For \(dX(t)=\beta(t)\,dt+\alpha(t)\,dW(t)\),

$$
dX(t)\,dt=0,\qquad dX(t)\,dW(t)=\alpha(t)\,dt,\qquad(dX(t))^2=\alpha^2(t)\,dt .
$$
:::

What is \(d[f(X(t))]\) for an Itô process \(X\) and \(f: \mathbb R\to\mathbb R\)? If \(dX=\beta\,dt\), the chain rule answers it.

:::thm Proposition 4.2.2
If \(f\) is continuously differentiable and \(X(t)=X(0)+\int_0^t\beta(s)\,ds\), then

$$
df(X(t))=f'(X(t))\,dX(t)=f'(X(t))\,\beta(t)\,dt .
$$
:::

:::note Heuristic derivation
Let \(dX=\beta\,dt+\alpha\,dW\) and \(f\in C^2\). By Taylor's formula, ignoring terms that go to \(0\) faster than \(dt\),

$$
d[f(X(t))]=f'(X)\,dX+\tfrac12f''(X)\,(dX)^2=f'(X)\,(\beta\,dt+\alpha\,dW)+\tfrac12f''(X)\,\big(\beta^2(dt)^2+2\alpha\beta\,dt\,dW+\alpha^2(dW)^2\big).
$$

With \((dt)^2=0\), \(dt\,dW=0\), \((dW)^2=dt\) this gives the formula below. This is not a proof; see Shreve for the proof.
:::

:::thm 4.2.3 Itô–Doeblin formula
Let \(dX(t)=\beta(t)\,dt+\alpha(t)\,dW(t)\) and \(f\in C^2\). Then

$$
d[f(X(t))]=f'(X(t))\,\beta(t)\,dt+\tfrac12f''(X(t))\,\alpha^2(t)\,dt+f'(X(t))\,\alpha(t)\,dW(t),
$$

that is,

$$
f(X(t))-f(X(0))=\int_0^tf'(X)\,\beta\,ds+\frac12\int_0^tf''(X)\,\alpha^2\,ds+\int_0^tf'(X)\,\alpha\,dW .
$$

The second integral is called the **Itô correction term**; it comes from \([W,W]_t=t\).
:::

:::thm Itô–Doeblin formula for Brownian motion
If \(f_t,f_x,f_{xx}\) exist and are continuous, then for \(t\ge0\)

$$
df(t,W(t))=f_t(t,W(t))\,dt+f_x(t,W(t))\,dW(t)+\tfrac12f_{xx}(t,W(t))\,dt .
$$
:::

:::thm Itô product rule
$$
d\big(X(t)Y(t)\big)=X(t)\,dY(t)+Y(t)\,dX(t)+dX(t)\,dY(t).
$$
:::

:::fix 교정
노트는 product rule을 \(f(t,x)=tx\)의 따름정리로 적었다. \(f(t,x)=tx\)로는 \(tW(t)\)만 나온다. 두 Itô process의 곱 공식은 2변수 Itô 공식을 \(f(x,y)=xy\)에 적용해야 한다.
:::

:::thm Generalized form
Let \(dS_t=\mu_t\,dt+\sigma_t\,dW_t\), where \(\mu_t=\mu(t,S_t)\) is the **drift** and \(\sigma_t=\sigma(t,S_t)\) the **diffusion coefficient**, and let \(f_t,f_s,f_{ss}\) be continuous. Then

$$
df(t,S_t)=\Big[f_t+f_s\,\mu_t+\tfrac12\sigma_t^2f_{ss}\Big]dt+f_s\,\sigma_t\,dW_t .
$$
:::

:::note Quadratic variation of an Itô process
If \(dX_t=a_t\,dt+b_t\,dW_t\), then \(d[X,X]_t=b_t^2\,dt\).
:::

:::fix 교정
노트는 \([X,X]_t=b_t^2\,dt\)라고 적었다. 좌변이 누적량이면 \(\int_0^tb_s^2\,ds\)이고, 미분 표기는 \(d[X,X]_t=b_t^2\,dt\)이다.
:::
