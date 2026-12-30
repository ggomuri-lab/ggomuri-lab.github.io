:::def 3.2.1 Stochastic process and filtration
(1) **stochastic process**는 \(\Omega\) 위의 random variable \(X(t)(\omega)\)의 모임이다. \([0,T]\)에서의 **continuous-time stochastic process**는 \((\Omega,\mathcal F,\mathbb P)\) 위의 \(\{X(t)(\omega):0\le t\le T\}\)이다. 이는 두 변수의 함수이다: \(t\)를 고정하면 random variable이고, \(\omega\)를 고정하면 \(t\)의 함수이며 이를 **sample path**라 한다.

(2) \(\mathcal F\)의 sub-\(\sigma\)-algebra의 모임 \(\{\mathcal F(t):0\le t\le T\}\)가 모든 \(s\le t\)에서 \(\mathcal F(s)\subset\mathcal F(t)\subset\mathcal F\)이면 **filtration**이다. process \(X\)에 대해

$$
\mathcal F^X(t):=\sigma(X(s),\,s\le t)
$$

는 \(\{\omega:X(s)(\omega)\le a\}\), \(s\le t\), \(a\in\mathbb R\)를 포함하는 가장 작은 \(\sigma\)-algebra이다.
:::

:::def 3.2.2 Adapted
모든 \(0\le t\le T\)에서 \(X(t)\)가 \(\mathcal F(t)\)-measurable이면 \(X\)는 \(\{\mathcal F(t)\}\)에 **adapted**이다. 즉 \(s\le t\)에 대해 \(X(s)(\omega)\)를 \(\mathcal F(t)\)의 정보로 알 수 있다.
:::

:::def 3.2.3 Martingale (continuous time)
다음을 만족하면 \(X\)는 \(\{\mathcal F(t)\}_{0\le t\le T}\)에 대한 **martingale**이다.

1. 모든 \(t\)에서 \(X(t)\in L^1(\Omega)\),
2. \(X\)는 \(\{\mathcal F(t)\}\)에 adapted,
3. 모든 \(0\le s\le t\le T\)에서 \(\mathbb E[X(t)\mid\mathcal F(s)]=X(s)\).
:::

:::def 3.2.4 Brownian motion
process \(\{W(t)\}_{0\le t<\infty}\)가 다음을 만족하면 **Brownian motion**이다.

1. \(W(0)=0\),
2. \(t\mapsto W(t)(\omega)\)는 continuous,
3. \(t\ge0\), \(s>0\)에서 \(W(t+s)-W(t)\sim N(0,s)\),
4. (independent increments) \(W(t+s)-W(t)\)는 \(\mathcal F^W(t)\)와 independent이다. 즉 \(0\le t_1<t_2<\dots<t_n\)에 대해 \(W(t_1),\,W(t_2)-W(t_1),\dots,W(t_n)-W(t_{n-1})\)은 independent이다.

특히 \(0\le s\le t\)에서 \(W(t)-W(s)\sim N(0,t-s)\)이다.
:::

:::def 3.2.5 Filtration for a Brownian motion
다음을 만족하는 filtration \(\mathcal F(t)\), \(t\ge0\)를 **Brownian motion \(W\)의 filtration**이라 한다.

1. \(W\)는 \(\mathcal F(t)\)에 adapted,
2. \(W(t+s)-W(t)\)는 \(\mathcal F(t)\)와 independent.
:::

:::ex Later increments
\(0\le t<u_1<u_2\)에 대해 \(W(u_2)-W(u_1)\)이 \(\mathcal F(t)\)와 independent임을 보여라.
:::

:::proof
정의에서 \(s=u_2-u_1\)로 두면 \(W(u_1+s)-W(u_1)\)은 \(\mathcal F(u_1)\)과 independent이다. \(\mathcal F(t)\subset\mathcal F(u_1)\)이므로 \(\mathcal F(t)\)와도 independent이다. ∎
:::
