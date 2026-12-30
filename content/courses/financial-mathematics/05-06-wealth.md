---
chapter: Chapter 5. Stochastic Differential Equations
title: 5.2 Portfolio Process and Wealth Equation
---
:::note Convention
\(dS(t)/S(t)=\alpha(t)\,dt+\sigma(t)\,dW(t)\), \(r\) is the risk-free rate, trading is continuous and there are no transaction costs.
:::

In the Black–Scholes–Merton setting the **portfolio process** \(\Delta(t)\) is adapted to \(\mathcal F(t)\): it is the number of units of the risky asset held at time \(t\), understood as the holding over a very short interval. Let \(X(0)=X_0\) be the initial investment and \(X_\Delta(t)\) the total wealth at time \(t\) of the self-financing portfolio \(\Delta\).

:::def Self-financing
No money flows in or out from outside: all gains and losses from trading the risky asset and the money market account are reinvested.
:::

At time \(t\) the amount \(\Delta(t)S(t)\) is in the risky asset. If \(X_\Delta(t)-\Delta(t)S(t)>0\) the rest is invested in the money market account; if it is negative, the shortfall is borrowed at rate \(r\). Since the account grows like \(e^{r\,dt}\approx1+r\,dt\), self-financing means

$$
X_\Delta(t+dt)=\big(X_\Delta(t)-\Delta(t)S(t)\big)(1+r\,dt)+\Delta(t)S(t+dt).
$$

:::thm Wealth equation
$$
dX_\Delta=\big(rX_\Delta+\Delta\,(\alpha-r)\,S\big)dt+\Delta\,\sigma\,S\,dW,
$$

that is,

$$
X_\Delta(t)=X_0+\int_0^t\big(rX_\Delta+\Delta(\alpha-r)S\big)ds+\int_0^t\Delta\,\sigma\,S\,dW .
$$

For the stochastic integral to be defined we need \(\mathbb P\big(\int_0^T\Delta^2\sigma^2S^2\,ds<\infty\big)=1\).
:::

:::proof
Subtracting \(X_\Delta(t)=(X_\Delta(t)-\Delta S)+\Delta S\),

$$
dX_\Delta=r(X_\Delta-\Delta S)\,dt+\Delta\,dS=r(X_\Delta-\Delta S)\,dt+\Delta\alpha S\,dt+\Delta\sigma S\,dW.\quad∎
$$
:::

:::fix 교정
노트의 적분형에는 초기값 \(X_0\)이 빠져 있다.
:::

:::ex 5.2.2 The state price density
Let \(dS=\alpha S\,dt+\sigma S\,dW\) and define

$$
\theta:=\frac{\alpha-r}{\sigma},\qquad\zeta(t):=\exp\Big\{-\theta W(t)-\big(r+\tfrac12\theta^2\big)t\Big\}.
$$

\(\theta\) is the **market price of risk** and \(\zeta\) the **state price density** process. Compute \(d\zeta\).
:::

:::proof
By the Itô formula,

$$
d\zeta=-\big(r+\tfrac12\theta^2\big)\zeta\,dt-\theta\zeta\,dW+\tfrac12\theta^2\zeta\,(dW)^2=-\theta\,\zeta\,dW-r\,\zeta\,dt .\quad∎
$$
:::
