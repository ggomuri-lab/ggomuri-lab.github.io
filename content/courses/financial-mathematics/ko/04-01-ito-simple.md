Brownian motion \(W\)는 \(t\)에 대해 continuous이므로, 각 \(\omega\)에 대해 Riemann integral

$$
I(\omega)=\int_0^1W(s)(\omega)\,ds
$$

이 존재하고 \(I\)는 random variable이다. 그러나 \(W\)는 nowhere differentiable이므로 \(W\)에 대한 적분에는 fundamental theorem of calculus를 쓸 수 없다. 목표는 stochastic process \(\alpha\)에 대해 다음을 정의하는 것이다.

$$
\int_0^t\alpha(s)\,dW(s)
$$

:::def Simple process
다음 꼴이면 \(\{\alpha(t)\}_{t\ge0}\)는 **simple process**이다.

$$
\alpha(t)(\omega)=\sum_{i=0}^{M-1}\alpha_i(\omega)\,\mathbf 1_{[t_i,t_{i+1})}(t)+\alpha_M(\omega)\,\mathbf 1_{[t_M,\infty)}(t),
$$

여기서 \(0=t_0<t_1<\dots<t_M\)은 partition이고 \(\alpha_0,\dots,\alpha_M\)은 random variable이다.
:::

각 \(\omega\)에 대해 \(t\mapsto\alpha(t)(\omega)\)는 piecewise constant이므로 적분을 Stieltjes integral로 정의할 수 있다. \(x\wedge y=\min\{x,y\}\)로 쓴다.

:::def 4.1.2 Itô integral of a simple process
\(t_{M+1}=\infty\)로 두고

$$
\int_0^t\alpha(s)\,dW(s):=\sum_{i=0}^{M}\alpha(t_i)\big[W(t_{i+1}\wedge t)-W(t_i\wedge t)\big].
$$
:::

:::fix 교정
노트의 구간은 \([t_i,t_{i-1})\)로 적혀 있는데 \([t_i,t_{i+1})\)이다.
:::

:::note Intuition: betting
\(0=t_0<t_1<\dots<t_M\)을 고정하고 증분 \(\Delta W_i\)에 betting한다고 생각하자. \(t_i\le s\le t_{i+1}\)에 대해 \(t_i\) 시점에 \(\alpha(t_i)\)의 액수로 \(W(s)-W(t_i)\)에 betting하면 결과는 \(\alpha(t_i)[W(s)-W(t_i)]\)이다. 따라서 \(t_k\le t\le t_{k+1}\)이면

$$
I(t)=\int_0^t\alpha(s)\,dW(s)=\sum_{i=0}^{k-1}\alpha(t_i)\big[W(t_{i+1})-W(t_i)\big]+\alpha(t_k)\big(W(t)-W(t_k)\big).
$$

이 적분의 의미는 \(t\)까지의 betting으로 얻는 결과(이익 또는 손실)의 총액이다. 즉 Brownian motion의 증분에 betting해서 얻을 수 있는 총 이익으로 생각할 수 있다.
:::

:::note Adapted integrands
\(\mathcal F(t)\)를 \(W\)의 filtration(시간 \(t\)까지 얻는 정보), \(\alpha(t)\)를 betting 전략을 나타내는 simple process라 하고 \(\alpha(t_i)\)는 \(\mathcal F(t_i)\)-measurable이라 하자. \(t_i\le t<t_{i+1}\)이면 \(\alpha(t)=\alpha(t_i)\)는 \(\mathcal F(t_i)\)-measurable이고 \(\mathcal F(t_i)\subset\mathcal F(t)\)이므로 \(\mathcal F(t)\)-measurable이다. 즉 stochastic integral에서는 **adapted**인 \(\alpha\)를 고려한다.
:::
