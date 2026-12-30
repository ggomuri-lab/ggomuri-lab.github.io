\(\tilde S(T)=\tilde S(t)\,e^{\sigma[W(T)-W(t)]+(r-\frac12\sigma^2)(T-t)}\)이고 지수 부분은 \(\mathcal F(t)\)와 independent이므로, independence lemma에 의해 \(\tilde{\mathbb E}[H(\tilde S(T))\mid\mathcal F(t)]=g(\tilde S(t))\)이다. 여기서

$$
g(x)=\int_{-\infty}^{\infty}H\Big(xe^{\sigma s+(r-\frac12\sigma^2)(T-t)}\Big)\frac{e^{-s^2/2(T-t)}}{\sqrt{2\pi(T-t)}}\,ds .
$$

:::thm Summary
기초자산이 (risk-neutral measure에서) \(dS=rS\,dt+\sigma S\,dW\)를 만족한다고 하자. payoff \(H(S(T))\)를 갖는 claim의 가격은

$$
u(t,x)=e^{-r(T-t)}\int_{-\infty}^{\infty}H\Big(xe^{\sigma s+(r-\frac12\sigma^2)(T-t)}\Big)e^{-\frac{s^2}{2(T-t)}}\,\frac{ds}{\sqrt{2\pi(T-t)}},
$$

이고, \(\Delta(t)=u_x(t,S(t))\)는 **replicating**(복제) portfolio이다.
:::

:::thm Black–Scholes formula for a European call
\(c(t,x)\)가 \(c_t-rc+rxc_x+\frac12\sigma^2x^2c_{xx}=0\), \(c(T,x)=(x-K)^+\)를 풀고 \(\tau=T-t\)라 하자. 그러면

$$
c(t,x)=x\,N(d_+(\tau,x))-Ke^{-r\tau}N(d_-(\tau,x)),
$$

$$
d_\pm=\frac{1}{\sigma\sqrt\tau}\Big[\ln\frac xK+\Big(r\pm\frac{\sigma^2}{2}\Big)\tau\Big],\qquad N(x)=\int_{-\infty}^{x}e^{-y^2/2}\,\frac{dy}{\sqrt{2\pi}}.
$$
:::

:::proof
\(y=s/\sqrt\tau\)로 두면

$$
c(t,x)=e^{-r\tau}\int_{-\infty}^{\infty}\Big(xe^{\sigma\sqrt\tau y+(r-\frac12\sigma^2)\tau}-K\Big)^+e^{-y^2/2}\,\frac{dy}{\sqrt{2\pi}}.
$$

피적분함수가 양수일 필요충분조건은 \(y>l:=\dfrac{1}{\sigma\sqrt\tau}\Big[\ln\dfrac Kx-\big(r-\tfrac12\sigma^2\big)\tau\Big]\)이다. 따라서

$$
c(t,x)=x\int_l^{\infty}e^{-\frac12(y-\sigma\sqrt\tau)^2}\frac{dy}{\sqrt{2\pi}}-Ke^{-r\tau}\int_l^{\infty}e^{-y^2/2}\,\frac{dy}{\sqrt{2\pi}} .
$$

\(z=y-\sigma\sqrt\tau\)로 두면 첫 적분은 \(N(-l+\sigma\sqrt\tau)=N(d_+)\)이고 둘째는 \(N(-l)=N(d_-)\)이다. ∎
:::

:::fix 교정
노트의 \(d_\pm\)에는 \(\ln\frac Kx\)로 적혀 있는데 \(\ln\frac xK\)이다. 치환 뒤의 \(e^{-z^2}\)는 \(e^{-z^2/2}\)이다. 요약의 \(dS=rS\,dt+\sigma S\,dW\)는 risk-neutral measure에서의 식이다.
:::

:::note Volatility
\(\sigma\)는 연간 변동성이다: 연간 변동성 = 일별 변동성 \(\times\sqrt{\text{거래일 수}}\).
:::
