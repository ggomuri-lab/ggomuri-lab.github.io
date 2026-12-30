---
chapter: Chapter 5. Stochastic Differential Equations
title: 5.3 The Black–Scholes–Merton Formula
---
Since \(\tilde S(T)=\tilde S(t)\,e^{\sigma[W(T)-W(t)]+(r-\frac12\sigma^2)(T-t)}\) and the exponential is independent of \(\mathcal F(t)\), the independence lemma gives \(\tilde{\mathbb E}[H(\tilde S(T))\mid\mathcal F(t)]=g(\tilde S(t))\), where

$$
g(x)=\int_{-\infty}^{\infty}H\Big(xe^{\sigma s+(r-\frac12\sigma^2)(T-t)}\Big)\frac{e^{-s^2/2(T-t)}}{\sqrt{2\pi(T-t)}}\,ds .
$$

:::thm Summary
Let the underlying satisfy \(dS=rS\,dt+\sigma S\,dW\) (under the risk-neutral measure). The price of the claim with payoff \(H(S(T))\) is

$$
u(t,x)=e^{-r(T-t)}\int_{-\infty}^{\infty}H\Big(xe^{\sigma s+(r-\frac12\sigma^2)(T-t)}\Big)e^{-\frac{s^2}{2(T-t)}}\,\frac{ds}{\sqrt{2\pi(T-t)}},
$$

and \(\Delta(t)=u_x(t,S(t))\) is the **replicating** portfolio.
:::

:::thm Black–Scholes formula for a European call
Let \(c(t,x)\) solve \(c_t-rc+rxc_x+\frac12\sigma^2x^2c_{xx}=0\), \(c(T,x)=(x-K)^+\), and let \(\tau=T-t\). Then

$$
c(t,x)=x\,N(d_+(\tau,x))-Ke^{-r\tau}N(d_-(\tau,x)),
$$

$$
d_\pm=\frac{1}{\sigma\sqrt\tau}\Big[\ln\frac xK+\Big(r\pm\frac{\sigma^2}{2}\Big)\tau\Big],\qquad N(x)=\int_{-\infty}^{x}e^{-y^2/2}\,\frac{dy}{\sqrt{2\pi}}.
$$
:::

:::proof
With \(y=s/\sqrt\tau\),

$$
c(t,x)=e^{-r\tau}\int_{-\infty}^{\infty}\Big(xe^{\sigma\sqrt\tau y+(r-\frac12\sigma^2)\tau}-K\Big)^+e^{-y^2/2}\,\frac{dy}{\sqrt{2\pi}}.
$$

The integrand is positive iff \(y>l:=\dfrac{1}{\sigma\sqrt\tau}\Big[\ln\dfrac Kx-\big(r-\tfrac12\sigma^2\big)\tau\Big]\). So

$$
c(t,x)=x\int_l^{\infty}e^{-\frac12(y-\sigma\sqrt\tau)^2}\frac{dy}{\sqrt{2\pi}}-Ke^{-r\tau}\int_l^{\infty}e^{-y^2/2}\,\frac{dy}{\sqrt{2\pi}} .
$$

With \(z=y-\sigma\sqrt\tau\) the first integral is \(N(-l+\sigma\sqrt\tau)=N(d_+)\), and the second is \(N(-l)=N(d_-)\). ∎
:::

:::fix 교정
노트의 \(d_\pm\)에는 \(\ln\frac Kx\)로 적혀 있는데 \(\ln\frac xK\)이다. 치환 뒤의 \(e^{-z^2}\)는 \(e^{-z^2/2}\)이다. 요약의 \(dS=rS\,dt+\sigma S\,dW\)는 risk-neutral measure에서의 식이다.
:::

:::note Volatility
\(\sigma\) is the annual volatility: annual volatility = daily volatility \(\times\sqrt{\text{number of trading days}}\).
:::
