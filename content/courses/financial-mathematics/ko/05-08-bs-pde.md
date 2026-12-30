\(dS(t)=\alpha S\,dt+\sigma S\,dW\) (\(\alpha,\sigma\)는 deterministic 상수)라 하고 \(H\)를 주어진 함수라 하자. 목표: \(0\le t\le T\)에서 payoff \(H(S(T))\)를 갖는 contingent claim의 가격을 구한다. European call이면 \(H(x)=(x-K)^+\), \(K\)는 행사가격이다.

:::note Assumptions
1. \(u_t,u_x,u_{xx}\)를 갖는 continuous \(u(t,x)\)가 있어 시간 \(t\)에서 claim의 가격이 \(u(t,S(t))\)이다. 즉 가격은 현재 기초자산 가격에만 의존한다.
2. 초기 재산 \(X_0\)인 portfolio \(\Delta(t)\)가 있어 \(t\le T\)에서 \(X_\Delta(t)=u(t,S(t))\)이다.
:::

:::proof Step 1. the PDE
가정 2에 의해 \(dX_\Delta=du(t,S(t))\)이다. 한편

$$
dX_\Delta=\big[rX_\Delta+(\alpha-r)\Delta S\big]dt+\Delta\sigma S\,dW,
$$

다른 한편 Itô formula에 의해

$$
du=\Big[u_t+\alpha Su_s+\tfrac12\sigma^2S^2u_{ss}\Big]dt+\sigma Su_s\,dW .
$$

\(dW\) 항을 비교하면 \(\Delta(t)=u_s(t,S(t))\)이다. \(dt\) 항을 비교하면

$$
u_t+rSu_s+\tfrac12\sigma^2S^2u_{ss}-ru=0 .
$$

a.s. \(S(t)>0\)이므로 모든 \(x>0\), \(0\le t\le T\)에서

$$
u_t-ru+rxu_x+\tfrac12\sigma^2x^2u_{xx}=0,\qquad u(T,x)=H(x).
$$

이것이 **Black–Scholes PDE**이다. \(\alpha\)가 나타나지 않는다: 가격은 \(S(t)\), \(t\), \(\sigma\), \(r\)에만 의존한다.
:::

:::proof Step 2. solving the PDE with an SDE
\(d\tilde S=r\tilde S\,dt+\sigma\tilde S\,dW\)를 생각하면 \(\tilde S(t)=\tilde S(0)\,e^{\sigma W(t)+(r-\frac12\sigma^2)t}\)이다. Itô formula와 PDE에 의해

$$
d\big[e^{-rt}u(t,\tilde S)\big]=e^{-rt}\Big(-ru+u_t+r\tilde Su_s+\tfrac12\sigma^2\tilde S^2u_{ss}\Big)dt+\sigma e^{-rt}\tilde Su_s\,dW=\sigma e^{-rt}\tilde Su_s\,dW .
$$

\(\mathbb E\big[\int_0^T\sigma^2e^{-2rs}\tilde S^2u_s^2\,ds\big]<\infty\)라 가정하자. 그러면 \(e^{-rt}u(t,\tilde S(t))\)는 martingale이므로

$$
e^{-rt}u(t,\tilde S(t))=\mathbb E\big[e^{-rT}H(\tilde S(T))\mid\mathcal F(t)\big],
$$

즉

$$
u(t,\tilde S(t))=e^{-r(T-t)}\,\mathbb E\big[H(\tilde S(T))\mid\mathcal F(t)\big].
$$

이것이 Black–Scholes PDE의 해의 **stochastic representation**이다.
:::

:::fix 교정
노트의 적분식 \(e^{-rt}u(t,\tilde S(t))=\int_0^t\cdots dW\)에는 초기값 \(u(0,\tilde S(0))\)이 빠져 있다.
:::
