:::def 4.2.1 Itô process
모든 \(t\le T\)에서 다음 꼴이면 stochastic process \(X\)는 **Itô process**이다.

$$
X(t)=X(0)+\int_0^t\beta(s)\,ds+\int_0^t\alpha(s)\,dW(s),
$$

여기서 \(\alpha,\beta\)는 \(\mathcal F(t)\)에 adapted이고 \(X(0)\)는 \(\mathcal F(0)\)-measurable이다.
:::

미분 표기로는

$$
dX(t)=\beta(t)\,dt+\alpha(t)\,dW(t),\qquad t\le T .
$$

이는 적분방정식의 형식적 표현이다. Itô calculus를 이해하는 데 직관적이다: 확률과정의 미분은 길이 \(dt\)인 구간에서의 forward increment이다.

$$
X(t+dt)-X(t)=\beta(t)\,dt+\alpha(t)\,\big(W(t+dt)-W(t)\big).
$$

Itô process의 model은 대체로 미분 형태에서 시작해서 만든다.

:::ex The Black–Scholes model
\(\{S(t),0\le t\le T\}\)를 주가라 하자. \([t,t+dt]\)에서 주식 한 주를 보유해서 생기는 수익률은 \(\dfrac{S(t+dt)-S(t)}{S(t)}\)이다. 이를 다음으로 모델화한다.

$$
\frac{dS(t)}{S(t)}=\alpha(t)\,dt+\sigma(t)\,dW(t),
$$

여기서 변동성 \(\sigma\)는 \(\mathcal F(t)\)에 adapted이다.
:::

:::proof
\(\mathcal F(t)\)가 주어지면 \(\sigma(t)\,(W(t+dt)-W(t))\)는 \(N(0,\sigma^2(t)\,dt)\)이고, 증분이 \(\mathcal F(t)\)와 independent이므로

$$
\mathbb E\big[\sigma(t)\big(W(t+dt)-W(t)\big)\mid\mathcal F(t)\big]=\sigma(t)\,\mathbb E\big[W(t+dt)-W(t)\big]=0 .
$$

따라서 모델은 \(dS(t)=\alpha(t)S(t)\,dt+\sigma(t)S(t)\,dW(t)\), 즉

$$
S(t)=S(0)+\int_0^t\alpha(s)S(s)\,ds+\int_0^t\sigma(s)S(s)\,dW(s).
$$

이는 stochastic differential equation(SDE)의 중요한 예이다.
:::

:::fix 교정
노트는 \(\sigma(t)\,dW(t)\sim N(0,\sigma^2(t)dt)\)라고 적었다. \(\sigma(t)\)가 random이면 이 분포는 \(\mathcal F(t)\)를 **조건으로 한** 분포이다.
:::

:::note What quadratic variation means
구분구적법에 의한 정적분의 정의에 따라

$$
\int_0^t\big(dW(s)\big)^2=\lim_{n\to\infty}\sum_{i=0}^{n-1}\big[W(t_{i+1})-W(t_i)\big]^2 .
$$

우변은 Brownian motion의 quadratic variation이므로

$$
\int_0^t\big(dW(s)\big)^2=[W,W](t)=t .
$$
:::
