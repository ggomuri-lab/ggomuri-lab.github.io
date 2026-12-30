:::def Ornstein–Uhlenbeck process
상수 \(a,\sigma\)에 대해 \(dX(t)=aX(t)\,dt+\sigma\,dW(t)\)로 주어지는 process를 **Ornstein–Uhlenbeck (OU) process**라 한다.
:::

:::proof Solving it \((a\ne0)\)
product rule에 의해

$$
d\big(e^{-at}X(t)\big)=e^{-at}\,dX-ae^{-at}X\,dt=\sigma e^{-at}\,dW(t).
$$

따라서 \(e^{-at}X(t)-X(0)=\int_0^t\sigma e^{-as}\,dW(s)\)이고

$$
X(t)=e^{at}X(0)+\sigma\int_0^te^{a(t-s)}\,dW(s)\ \sim\ N\Big(e^{at}X(0),\ \frac{\sigma^2}{2a}\big(e^{2at}-1\big)\Big).
$$
:::

:::def Mean reversion
\(dX(t)=(b-X(t))\,dt+\sigma\,dW(t)\)인 OU process를 **mean-reverting**이라 한다.
:::

:::proof
$$
d\big[e^t(b-X(t))\big]=e^t(b-X)\,dt-e^t\,dX=-\sigma e^t\,dW(t).
$$

따라서 \(e^t(b-X(t))-(b-X(0))=-\sigma\int_0^te^s\,dW(s)\), 즉

$$
X(t)=b-e^{-t}\big(b-X(0)\big)+\sigma\int_0^te^{s-t}\,dW(s).
$$
:::

:::fix 교정
노트의 마지막 식은 \(b-e^{t}(b-X(0))\)로 적혀 있는데 \(e^{-t}\)이다. \(e^t\)라면 평균회귀가 아니라 발산한다.
:::

:::thm Stochastic representation of a PDE solution
\(u\in C^2\)가 다음을 풀고

$$
u_t+b(t,x)\,u_x+\tfrac12a^2(t,x)\,u_{xx}=0,\qquad u(T,x)=\psi(x),\quad0\le t\le T,
$$

\(dX(t)=b(t,X)\,dt+a(t,X)\,dW(t)\)이며 \(\mathbb E\big[\int_0^Tu_x^2a^2\,ds\big]<\infty\)라 하자. 그러면

$$
u(t,x)=\mathbb E\big[\psi(X(T))\mid X(t)=x\big].
$$

이를 해의 **stochastic representation**이라 한다.
:::

:::proof
Itô formula에 의해

$$
du(t,X(t))=\Big(u_t+bu_x+\tfrac12a^2u_{xx}\Big)dt+au_x\,dW=a\,u_x\,dW .
$$

따라서 \(u(t,X(t))=u(0,X(0))+\int_0^ta\,u_x\,dW\)는 martingale이다. \(t<T\)에서 \(X(t)\)가 \(\mathcal F(t)\)-measurable이므로

$$
\mathbb E[u(T,X(T))\mid X(t)]=\mathbb E\big[\mathbb E[u(T,X(T))\mid\mathcal F(t)]\mid X(t)\big]=\mathbb E[u(t,X(t))\mid X(t)]=u(t,X(t)).\quad∎
$$
:::

:::fix 교정
노트의 마지막 식은 \(u(T,T(x))\), \(X(t)=t\)로 적혀 있다. \(u(T,X(T))\), \(X(t)=x\)이다.
:::
