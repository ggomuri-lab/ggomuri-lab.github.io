파생상품의 가격은 기초자산 가격에 따라 결정된다. 따라서 가격을 구하려면 먼저 기초자산의 확률과정을 모형화한다. 연속 복리 이자율 \(r\)와 위험자산의 가격과정 \(S(t)\)를 가지고, 무위험 money market account를 포함한 연속 모형을 만든다. \(M(t)\)를 시간 \(0\)에 1달러를 저축한 money market account의 시간 \(t\)에서의 가치라 하자.

$$
M(t):=e^{rt},\qquad M(0)=1 .
$$

:::note Convention
\((\Omega,\mathcal F,\mathbb P)\)는 위험자산의 sample space, \(W(t)\)는 Brownian motion, \(\mathcal F(t)\)는 \(W\)의 filtration, \(\alpha(t)\)(drift)와 \(\sigma(t)\)(diffusion)는 adapted process이다.
:::

위험자산의 가격은 \(dS=\alpha(t)S\,dt+\sigma(t)S\,dW\)를 만족하고, 그 해는

$$
S(t)=S(0)\exp\Big\{\int_0^t\sigma(s)\,dW(s)+\int_0^t\big(\alpha(s)-\tfrac12\sigma^2(s)\big)ds\Big\}.
$$

상수 \(\alpha,\sigma\)이면 \(S(t)=S(0)\,e^{\sigma W(t)+(\alpha-\frac12\sigma^2)t}\)이다. 그러면 \(s\le t\)에서

$$
\frac{S(t)}{S(s)}=e^{\sigma[W(t)-W(s)]+(\alpha-\frac12\sigma^2)(t-s)},
$$

이는 \([s,t]\)에서의 gross return이다. \(W(t)-W(s)\)는 \(\mathcal F(s)\)와 independent이므로 \(S(s)\)와도 independent이다.

:::ex 5.2.1 The probability of finishing above K
\(S(t):=S(0)e^{\sigma W(t)+\nu t}\), \(\tau=T-t\)라 하자. 다음을 보여라.

$$
\mathbb P\big(S(T)>K\mid S(t)=x\big)=N\Big(\frac{\ln(x/K)+\nu\tau}{\sigma\sqrt\tau}\Big).
$$
:::

:::proof
\(S(T)=S(t)\,e^{\sigma(W(T)-W(t))+\nu\tau}\)이고 증분은 \(S(t)\)와 independent이다. 따라서

$$
\mathbb P(S(T)>K\mid S(t)=x)=\mathbb P\big(xe^{\sigma(W(T)-W(t))+\nu\tau}>K\big)=\mathbb P\Big(W(T)-W(t)>\frac1\sigma\ln\frac{Ke^{-\nu\tau}}{x}\Big).
$$

\(-(W(T)-W(t))/\sqrt\tau\sim N(0,1)\)이므로 이 값은

$$
N\Big(-\frac{1}{\sigma\sqrt\tau}\ln\frac{Ke^{-\nu\tau}}{x}\Big)=N\Big(\frac{\ln(x/K)+\nu\tau}{\sigma\sqrt\tau}\Big).\quad∎
$$
:::
