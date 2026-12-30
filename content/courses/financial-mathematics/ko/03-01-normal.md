:::def Normal random variables
\(\phi(t)=\dfrac{1}{\sqrt{2\pi}}e^{-t^2/2}\)라 하자. \(Z\)가 density \(\phi\)를 가지면 **standard normal** random variable이라 하고 \(Z\sim N(0,1)\)로 쓴다. \(X\)의 density가

$$
\frac{1}{\sigma\sqrt{2\pi}}\,e^{-\frac{(x-\mu)^2}{2\sigma^2}},
$$

이면 **normal** random variable이라 하고 \(X\sim N(\mu,\sigma^2)\)로 쓴다.

\(Z\)의 **cumulative distribution function**은

$$
N(x):=\mathbb P(Z\le x)=\int_{-\infty}^{x}\frac{1}{\sqrt{2\pi}}e^{-t^2/2}\,dt .
$$

\(Z\sim N(0,1)\)이면 \(\sigma Z+\mu\sim N(\mu,\sigma^2)\)이다. 또 \(N(x)+N(-x)=1\)이다.
:::

:::ex Two expectations
\(Z\sim N(0,1)\), \(a,b,c>0\)라 하자. 그러면

$$
\mathbb E\big[(e^Z-c)^+\big]=e^{1/2}N(1-\ln c)-c\,N(-\ln c),
$$

$$
\mathbb E\big[(ae^{bZ}-c)^+\big]=a\,e^{b^2/2}N\Big(b+\frac1b\ln\frac ac\Big)-c\,N\Big(\frac1b\ln\frac ac\Big).
$$

여기서 \(x^+=\frac12(|x|+x)\)이다.
:::

:::proof 보충 풀이
\(d=\frac1b\ln\frac ac\)라 하면 \(ae^{bz}>c\)일 필요충분조건은 \(z>-d\)이다. 따라서

$$
\mathbb E\big[(ae^{bZ}-c)^+\big]=a\int_{-d}^{\infty}e^{bz}\phi(z)\,dz-c\,\mathbb P(Z>-d).
$$

\(e^{bz}\phi(z)=e^{b^2/2}\phi(z-b)\)이므로 첫 적분은 \(e^{b^2/2}\,\mathbb P(Z>-d-b)=e^{b^2/2}N(d+b)\)이고, \(\mathbb P(Z>-d)=N(d)\)이다. 첫 번째 식은 \(a=b=1\)인 경우이다. ∎
:::

:::fix 교정
노트의 두 번째 식은 \(ae^{Z}\)와 \(\ln\frac bc\)로 적혀 있다. 우변에 \(b\)가 나타나려면 \(ae^{bZ}\)이어야 하고, 로그 안은 \(\frac ac\)이다. 노트에 풀이는 없어 덧붙였다.
:::

:::def 3.1.3 Moment generating function
\(X\)의 **moment generating function**과 **characteristic function**은

$$
M_X(t):=\mathbb E[e^{tX}],\qquad\varphi_X(t):=\mathbb E[e^{itX}]\qquad(t\in\mathbb R).
$$

characteristic function은 항상 존재하지만 MGF는 항상 존재하지는 않는다.
:::

:::note MGF of a normal variable
\(Z\sim N(0,1)\)이면

$$
M_Z(t)=\frac{1}{\sqrt{2\pi}}\int_{\mathbb R}e^{tz}e^{-z^2/2}\,dz=\frac{e^{t^2/2}}{\sqrt{2\pi}}\int_{\mathbb R}e^{-(z-t)^2/2}\,dz=e^{t^2/2}.
$$

\(Y=\sigma Z+\mu\sim N(\mu,\sigma^2)\)이면

$$
M_Y(t)=e^{t\mu}\,\mathbb E[e^{t\sigma Z}]=e^{t\mu+t^2\sigma^2/2}.
$$
:::

:::thm 3.1.4
두 random variable이 \(0\)의 근방에서 유한한 같은 MGF를 가지면 같은 distribution을 갖는다.
:::

:::fix 교정
노트에는 "MGF가 같으면"이라고만 되어 있다. MGF가 \(0\)의 근방에서 유한해야 한다.
:::

:::ex 3.1.8 The exponential of a normal variable
\(X\sim N(\mu,\sigma^2)\), \(Y:=e^X\)라 하자. \(\mathbb E[Y]\), \(\operatorname{Var}(Y)\), \(Y\)의 density를 구하여라.
:::

:::proof
\(\mathbb E[Y]=M_X(1)=e^{\mu+\sigma^2/2}\)이고

$$
\operatorname{Var}(Y)=\mathbb E[e^{2X}]-(\mathbb E[Y])^2=e^{2\mu+2\sigma^2}-e^{2\mu+\sigma^2}=e^{2\mu+\sigma^2}\big(e^{\sigma^2}-1\big).
$$

\(y\le0\)이면 \(F_Y(y)=\mathbb P(e^X\le y)=0\)이다. \(y>0\)이면

$$
F_Y(y)=\mathbb P(X\le\ln y)=\frac{1}{\sigma\sqrt{2\pi}}\int_{-\infty}^{\ln y}e^{-\frac{(x-\mu)^2}{2\sigma^2}}\,dx,
$$

따라서

$$
f_Y(y)=F_Y'(y)=\frac{1}{\sigma y\sqrt{2\pi}}\,e^{-\frac{(\ln y-\mu)^2}{2\sigma^2}}.
$$
:::

:::def 3.1.9 Lognormal distribution
\(\ln Y\sim N(\mu,\sigma^2)\)이면 \(Y\)는 **lognormal distribution**을 갖는다. 동치로 \(X\sim N(\mu,\sigma^2)\)에 대해 \(Y=e^X\)이다.
:::
