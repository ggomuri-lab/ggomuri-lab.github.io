:::note The multiplication table in differential form
앞의 결과는 \((dW(t))^2=dt\)로 쓸 수 있다. 3장에서 다음도 확인했다.

$$
\lim_{n\to\infty}\sum_{i=0}^{n-1}(t_{i+1}-t_i)^2=0,\qquad\lim_{n\to\infty}\sum_{i=0}^{n-1}(t_{i+1}-t_i)\big(W(t_{i+1})-W(t_i)\big)=0 .
$$

따라서 \((dt)^2=0\), \(dt\,dW(t)=0\)이다. \(dX(t)=\beta(t)\,dt+\alpha(t)\,dW(t)\)이면

$$
dX(t)\,dt=0,\qquad dX(t)\,dW(t)=\alpha(t)\,dt,\qquad(dX(t))^2=\alpha^2(t)\,dt .
$$
:::

Itô process \(X\)와 \(f: \mathbb R\to\mathbb R\)에 대해 \(d[f(X(t))]\)는 무엇인가? \(dX=\beta\,dt\)이면 chain rule이 답이다.

:::thm Proposition 4.2.2
\(f\)가 continuously differentiable이고 \(X(t)=X(0)+\int_0^t\beta(s)\,ds\)이면

$$
df(X(t))=f'(X(t))\,dX(t)=f'(X(t))\,\beta(t)\,dt .
$$
:::

:::note Heuristic derivation
\(dX=\beta\,dt+\alpha\,dW\), \(f\in C^2\)라 하자. Taylor's formula에서 \(dt\)보다 빨리 \(0\)으로 가는 항을 무시하면

$$
d[f(X(t))]=f'(X)\,dX+\tfrac12f''(X)\,(dX)^2=f'(X)\,(\beta\,dt+\alpha\,dW)+\tfrac12f''(X)\,\big(\beta^2(dt)^2+2\alpha\beta\,dt\,dW+\alpha^2(dW)^2\big).
$$

\((dt)^2=0\), \(dt\,dW=0\), \((dW)^2=dt\)를 쓰면 아래 공식이 나온다. 이것은 증명이 아니다. 증명은 Shreve를 참조한다.
:::

:::thm 4.2.3 Itô–Doeblin formula
\(dX(t)=\beta(t)\,dt+\alpha(t)\,dW(t)\), \(f\in C^2\)라 하자. 그러면

$$
d[f(X(t))]=f'(X(t))\,\beta(t)\,dt+\tfrac12f''(X(t))\,\alpha^2(t)\,dt+f'(X(t))\,\alpha(t)\,dW(t),
$$

즉

$$
f(X(t))-f(X(0))=\int_0^tf'(X)\,\beta\,ds+\frac12\int_0^tf''(X)\,\alpha^2\,ds+\int_0^tf'(X)\,\alpha\,dW .
$$

두 번째 적분을 **Itô correction term**이라 한다. 이는 \([W,W]_t=t\)에서 온다.
:::

:::thm Itô–Doeblin formula for Brownian motion
\(f_t,f_x,f_{xx}\)가 존재하고 continuous이면 \(t\ge0\)에서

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
\(dS_t=\mu_t\,dt+\sigma_t\,dW_t\)라 하자. 여기서 \(\mu_t=\mu(t,S_t)\)는 **drift**, \(\sigma_t=\sigma(t,S_t)\)는 **diffusion coefficient**이고, \(f_t,f_s,f_{ss}\)는 continuous이다. 그러면

$$
df(t,S_t)=\Big[f_t+f_s\,\mu_t+\tfrac12\sigma_t^2f_{ss}\Big]dt+f_s\,\sigma_t\,dW_t .
$$
:::

:::note Quadratic variation of an Itô process
\(dX_t=a_t\,dt+b_t\,dW_t\)이면 \(d[X,X]_t=b_t^2\,dt\)이다.
:::

:::fix 교정
노트는 \([X,X]_t=b_t^2\,dt\)라고 적었다. 좌변이 누적량이면 \(\int_0^tb_s^2\,ds\)이고, 미분 표기는 \(d[X,X]_t=b_t^2\,dt\)이다.
:::
