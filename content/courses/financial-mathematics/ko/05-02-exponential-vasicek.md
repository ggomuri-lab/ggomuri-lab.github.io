:::ex 5.1.3 Exponential Vasicek model
다음을 풀고 \(\mathbb E[r(t)]\)를 구하여라.

$$
dr(t)=r(t)\big(\eta-a\ln r(t)\big)dt+\sigma r(t)\,dW(t),
$$

여기서 \(\eta,\sigma\ge0\), \(a>0\)는 상수이다.
:::

:::proof Step 1. \(dz=-az\,dt+\sigma\,dW\)
\(f(t,x)=e^{at}x\)로 두면 \(f_t=ae^{at}x\), \(f_x=e^{at}\), \(f_{xx}=0\)이다. Itô formula에 의해

$$
d\big(e^{at}z(t)\big)=ae^{at}z\,dt+e^{at}dz=\sigma e^{at}\,dW(t),
$$

따라서

$$
z(t)=z(0)\,e^{-at}+\int_0^t\sigma e^{-a(t-s)}\,dW(s).
$$
:::

:::proof Step 2. \(dy=(\theta-ay)\,dt+\sigma\,dW\)
\(z=y-\theta/a\)로 두자. 그러면 \(dz=-az\,dt+\sigma\,dW\)이고 Step 1에 의해

$$
y(t)=y(0)\,e^{-at}+\frac\theta a\big(1-e^{-at}\big)+\int_0^t\sigma e^{-a(t-s)}\,dW(s).
$$
:::

:::proof Step 3. \(x=e^y\)
Itô formula와 \((dy)^2=\sigma^2dt\)에 의해

$$
dx=e^y\,dy+\tfrac12e^y(dy)^2=x\big(\theta-a\ln x+\tfrac12\sigma^2\big)dt+\sigma x\,dW.
$$
:::

:::proof Step 4. solution and expectation
\(\theta=\eta-\sigma^2/2\)로 잡는다. 그러면 \(x\)는 \(x(0)=r(0)\)인 주어진 SDE의 해이고

$$
r(t)=\exp\Big\{\ln r(0)\,e^{-at}+\frac\theta a\big(1-e^{-at}\big)+\sigma\int_0^te^{-a(t-s)}\,dW(s)\Big\}.
$$

Itô isometry에 의해 \(\sigma\int_0^te^{-a(t-s)}dW(s)\sim N\Big(0,\dfrac{\sigma^2}{2a}\big(1-e^{-2at}\big)\Big)\)이다. \(X\sim N(0,\alpha^2)\)이면 \(\mathbb E[e^X]=e^{\alpha^2/2}\)이므로

$$
\mathbb E[r(t)]=\exp\Big\{\ln r(0)\,e^{-at}+\frac\theta a\big(1-e^{-at}\big)+\frac{\sigma^2}{4a}\big(1-e^{-2at}\big)\Big\}.\quad∎
$$
:::

:::fix 교정
노트는 \(a\)가 nonnegative라고 했는데 \(\theta/a\)를 쓰므로 \(a>0\)이어야 한다. 또 Step 2의 적분 안 지수 \(e^{-(t-s)}\)는 \(e^{-a(t-s)}\)이다.
:::
