:::ex Back to the integral of W
Itô–Doeblin formula로 \(\int_0^TW_t\,dW_t\)를 계산하여라.
:::

:::proof
\(W_t\)가 보통의 변수라면 답은 \(\frac12W_T^2\)이므로 \(f(t,x)=\frac12x^2\)을 잡는다. 그러면 \(f_t=0\)이고

$$
df(t,W_t)=W_t\,dW_t+\tfrac12dt .
$$

적분하면 \(\frac12W_T^2=\int_0^TW_t\,dW_t+\frac12T\), 즉

$$
\int_0^TW_t\,dW_t=\tfrac12\big(W_T^2-T\big).\quad∎
$$
:::

:::def Multi-dimensional Brownian motion
각 \(W_i\)가 one-dimensional Brownian motion이고 \(i\ne j\)이면 \(W_i\), \(W_j\)가 independent인 process \(W(t)=(W_1(t),\dots,W_d(t))\)를 **\(d\)-dimensional Brownian motion**이라 한다. \(W\)의 filtration \(\mathcal F(t)\)는 \(0\le s<t\)에서 \(W(t)-W(s)\)가 \(\mathcal F(s)\)와 independent인 것이다.
:::

:::def Multi-dimensional Itô process
\(\mathcal F(t):=\sigma(W(s):s\le t)\), \(\beta,\alpha_1,\dots,\alpha_d\)는 adapted, \(\mathbb P\big(\int_0^t\alpha_i^2(s)\,ds<\infty\big)=1\)이라 하자. 그러면

$$
X(t):=X(0)+\int_0^t\beta(s)\,ds+\sum_{i=1}^{d}\int_0^t\alpha_i(s)\,dW_i(s),
$$

즉 미분 형태로 \(dX=\beta\,dt+\sum_i\alpha_i\,dW_i\)인 것을 **multi-dimensional Itô process**라 한다.
:::

:::thm 4.2.9 Cross variation
\(W_i\)와 \(W_j\)가 independent이면 cross variation은 \(0\)이다: \(i\ne j\)에서 \(dW_i(t)\,dW_j(t)=0\).
:::

:::proof
\([0,T]\)의 partition \(\Pi\)에 대해 sampled cross variation을 다음으로 정의한다.

$$
C_\Pi:=\sum_{k=0}^{n-1}\big[W_i(t_{k+1})-W_i(t_k)\big]\big[W_j(t_{k+1})-W_j(t_k)\big].
$$

두 인수는 independent이고 평균이 \(0\)이므로 \(\mathbb E[C_\Pi]=0\)이다. \(C_\Pi^2\)의 교차항도 평균이 \(0\)이므로

$$
\operatorname{Var}(C_\Pi)=\mathbb E[C_\Pi^2]=\sum_{k=0}^{n-1}(t_{k+1}-t_k)^2\le\|\Pi\|\,T\to0 .
$$

따라서 \(L^2\)에서 \(C_\Pi\to0\)이다. ∎
:::

:::note Products of differentials
\(dX=\beta\,dt+\sum_i\alpha_i\,dW_i\), \(dY=\gamma\,dt+\sum_i\delta_i\,dW_i\)라 하자. \((dt)^2=0\), \(dt\,dW_i=0\), \((dW_i)^2=dt\), \(dW_i\,dW_j=0\) \((i\ne j)\)를 쓰면

$$
(dX)^2=\Big(\sum_{i=1}^d\alpha_i^2\Big)dt,\qquad(dY)^2=\Big(\sum_{i=1}^d\delta_i^2\Big)dt,\qquad dX\,dY=\Big(\sum_{i=1}^d\alpha_i\delta_i\Big)dt .
$$
:::

:::fix 교정
노트는 \((dX)^2=\big(\sum\alpha_i\big)^2dt\)라고 적었다. \(i\ne j\)인 교차항은 \(0\)이므로 \(\sum\alpha_i^2\,dt\)이다.
:::

:::thm 4.2.10 Two-dimensional Itô formula
\(f(x,y)\in C^2\)에 대해

$$
df(X,Y)=f_x\,dX+f_y\,dY+\tfrac12f_{xx}\,(dX)^2+\tfrac12f_{yy}\,(dY)^2+f_{xy}\,dX\,dY .
$$
:::
