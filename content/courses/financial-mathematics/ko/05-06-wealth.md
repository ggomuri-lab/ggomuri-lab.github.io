:::note Convention
\(dS(t)/S(t)=\alpha(t)\,dt+\sigma(t)\,dW(t)\), \(r\)는 무위험 이자율이고, 거래는 연속적으로 이루어지며 거래 비용은 없다.
:::

Black–Scholes–Merton 환경에서 **portfolio process** \(\Delta(t)\)는 \(\mathcal F(t)\)에 adapted이다. \(\Delta(t)\)는 시간 \(t\)에서 보유한 위험자산의 개수로, 아주 짧은 구간에서의 보유량으로 이해한다. \(X(0)=X_0\)를 초기 투자 비용, \(X_\Delta(t)\)를 self-financing portfolio \(\Delta\)를 가진 시간 \(t\)의 총 재산이라 하자.

:::def Self-financing
외부로부터의 자금 흐름이 없다: 위험자산과 money market account의 거래에서 얻은 모든 손익은 재투자된다.
:::

시간 \(t\)에 위험자산에 투자한 금액은 \(\Delta(t)S(t)\)이다. \(X_\Delta(t)-\Delta(t)S(t)>0\)이면 남는 돈을 money market account에 투자하고, 음수이면 부족한 만큼 이자율 \(r\)로 대출한다. account는 \(e^{r\,dt}\approx1+r\,dt\)로 증가하므로 self-financing 조건은

$$
X_\Delta(t+dt)=\big(X_\Delta(t)-\Delta(t)S(t)\big)(1+r\,dt)+\Delta(t)S(t+dt).
$$

:::thm Wealth equation
$$
dX_\Delta=\big(rX_\Delta+\Delta\,(\alpha-r)\,S\big)dt+\Delta\,\sigma\,S\,dW,
$$

즉

$$
X_\Delta(t)=X_0+\int_0^t\big(rX_\Delta+\Delta(\alpha-r)S\big)ds+\int_0^t\Delta\,\sigma\,S\,dW .
$$

stochastic integral이 정의되려면 \(\mathbb P\big(\int_0^T\Delta^2\sigma^2S^2\,ds<\infty\big)=1\)이 필요하다.
:::

:::proof
\(X_\Delta(t)=(X_\Delta(t)-\Delta S)+\Delta S\)를 빼면

$$
dX_\Delta=r(X_\Delta-\Delta S)\,dt+\Delta\,dS=r(X_\Delta-\Delta S)\,dt+\Delta\alpha S\,dt+\Delta\sigma S\,dW.\quad∎
$$
:::

:::fix 교정
노트의 적분형에는 초기값 \(X_0\)이 빠져 있다.
:::

:::ex 5.2.2 The state price density
\(dS=\alpha S\,dt+\sigma S\,dW\)라 하고 다음을 정의한다.

$$
\theta:=\frac{\alpha-r}{\sigma},\qquad\zeta(t):=\exp\Big\{-\theta W(t)-\big(r+\tfrac12\theta^2\big)t\Big\}.
$$

\(\theta\)는 **market price of risk**(위험 시장 가격), \(\zeta\)는 **state price density** process이다. \(d\zeta\)를 계산하여라.
:::

:::proof
Itô formula에 의해

$$
d\zeta=-\big(r+\tfrac12\theta^2\big)\zeta\,dt-\theta\zeta\,dW+\tfrac12\theta^2\zeta\,(dW)^2=-\theta\,\zeta\,dW-r\,\zeta\,dt .\quad∎
$$
:::
