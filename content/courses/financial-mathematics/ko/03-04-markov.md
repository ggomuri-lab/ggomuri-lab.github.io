:::def 3.2.13 Markov process
\(\{X(t)\}\)가 \(\{\mathcal F(t)\}\)에 adapted라 하자. 모든 \(0\le s\le t\le T\)와 모든 bounded Borel function \(f\)에 대해 다음을 만족하는 Borel function \(g\)가 있으면 **Markov process**이다.

$$
\mathbb E[f(X(t))\mid\mathcal F(s)]=g(X(s)).
$$
:::

:::note Recall: independence lemma
\(Y\)가 \(\mathcal G\)와 independent이고 \(X\)가 \(\mathcal G\)-measurable이면 \(g(x)=\mathbb E[f(x,Y)]\)에 대해 \(\mathbb E[f(X,Y)\mid\mathcal G]=g(X)\)이다.
:::

:::ex 3.2.14 Brownian motion is Markov
:::

:::proof
independence lemma에 의해

$$
\mathbb E[f(W(t))\mid\mathcal F(s)]=\mathbb E\big[f(W(t)-W(s)+W(s))\mid\mathcal F(s)\big]=g(W(s)),
$$

여기서 \(W(t)-W(s)\sim N(0,t-s)\)이므로

$$
g(x)=\mathbb E[f(x+W(t)-W(s))]=\int_{-\infty}^{\infty}f(z)\,\frac{1}{\sqrt{2\pi(t-s)}}\,e^{-\frac{(z-x)^2}{2(t-s)}}\,dz.\quad∎
$$
:::

:::ex 3.2.15 Brownian motion with drift
\(X(t)=\mu t+W(t)\)가 Markov임을 보여라.
:::

:::proof
\(X(t)=X(s)+\big[\mu(t-s)+W(t)-W(s)\big]\)로 쓴다. \(X(s)\)는 \(\mathcal F(s)\)-measurable이고, 괄호 안은 \(\mathcal F(s)\)와 independent이며 분포가 \(N(\mu(t-s),t-s)\)이다. 따라서 \(\mathbb E[f(X(t))\mid\mathcal F(s)]=g(X(s))\)이고

$$
g(x)=\int_{-\infty}^{\infty}f(z)\,\frac{1}{\sqrt{2\pi(t-s)}}\,e^{-\frac{(z-x-\mu(t-s))^2}{2(t-s)}}\,dz.\quad∎
$$
:::

:::ex 3.2.16 The Black–Scholes stock price is Markov
risk-neutral Black–Scholes model은 다음과 같다.

$$
S(t)=S(0)\exp\Big\{\sigma W(t)+\big(r-\tfrac12\sigma^2\big)t\Big\}.
$$

\(S\)를 기초자산 가격, \(C(S)\)를 **contingent claim**(가치가 원자산의 지불금액 함수로 정의되는 계약)의 payoff function이라 하자. \(\mathbb E[C(S(T))\mid\mathcal F(t)]=g(S(t))\)임을 보여라.
:::

:::proof
다음이 성립한다.

$$
S(T)=S(t)\exp\Big\{\sigma\big(W(T)-W(t)\big)+\big(r-\tfrac12\sigma^2\big)(T-t)\Big\}.
$$

\(W(T)-W(t)\)는 \(\mathcal F(t)\)와 independent이고 \(S(t)\)는 \(\mathcal F(t)\)-measurable이다. independence lemma에 의해 다음의 \(g\)로 성립한다.

$$
g(x)=\int_{-\infty}^{\infty}C\Big(xe^{\sigma y+(r-\frac12\sigma^2)(T-t)}\Big)\frac{1}{\sqrt{2\pi(T-t)}}\,e^{-\frac{y^2}{2(T-t)}}\,dy .
$$

따라서 \(S(t)\)는 Markov process이다. ∎
:::
