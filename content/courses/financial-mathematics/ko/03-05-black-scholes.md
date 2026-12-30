geometric Brownian motion은 금융수학에서 주가와 같은 기초자산의 통계적 속성을 반영하는 확률과정 중 하나이다: 미래의 주가는 불확실하고, 주가는 연속적으로 변하며 lognormal distribution을 따르고, (로그) 수익률은 normal distribution을 따른다.

:::ex 3.2.18 The price of a European call
\(S(t)=S(0)\,e^{\sigma W(t)+(r-\frac12\sigma^2)t}\)라 하자. strike \(K\), 만기 \(T\)인 call option의 payoff 기댓값을 무위험 이자율 \(r\)로 할인한 가격을 구하여라.

$$
e^{-rT}\,\mathbb E\big[(S(T)-K)^+\big].
$$
:::

:::thm Black–Scholes formula
다음과 같이 두면

$$
d_\pm=\frac{1}{\sigma\sqrt T}\Big[\ln\frac{S(0)}{K}+\Big(r\pm\frac{\sigma^2}{2}\Big)T\Big],
$$

$$
\mathbb E\big[e^{-rT}(S(T)-K)^+\big]=S(0)\,N(d_+)-Ke^{-rT}N(d_-).
$$
:::

:::proof Step 1. the exercise region
\(S(T)>K\)일 필요충분조건은

$$
W(T)>x_0:=\frac1\sigma\Big[\ln\frac{K}{S(0)}-\Big(r-\tfrac12\sigma^2\Big)T\Big].
$$

따라서

$$
e^{-rT}\mathbb E[(S(T)-K)^+]=e^{-rT}\int_{x_0}^{\infty}\Big(S(0)e^{\sigma x+(r-\frac12\sigma^2)T}-K\Big)\frac{e^{-x^2/2T}}{\sqrt{2\pi T}}\,dx .
$$
:::

:::proof Step 2. change of variables
\(x=\sqrt T\,y\)로 두고 완전제곱식을 만들면

$$
e^{-rT}\mathbb E[(S(T)-K)^+]=S(0)\int_{x_0/\sqrt T}^{\infty}\frac{e^{-\frac12(y-\sigma\sqrt T)^2}}{\sqrt{2\pi}}\,dy-Ke^{-rT}\int_{x_0/\sqrt T}^{\infty}\frac{e^{-y^2/2}}{\sqrt{2\pi}}\,dy .
$$

첫 적분에서 \(z=y-\sigma\sqrt T\)로 둔다. \(\int_{-x}^{\infty}\phi=N(x)\)이고 \(-x_0/\sqrt T=d_-\), \(-x_0/\sqrt T+\sigma\sqrt T=d_+\)이므로 공식을 얻는다. ∎
:::

:::fix 교정
노트는 \(K\)를 spot price라고 적었는데 strike price이다. 또 \(x_0\)의 첫 식에는 \(\frac1\sigma\)이 뒤 항 \((r-\frac12\sigma^2)T\)에 곱해져 있지 않다.
:::
