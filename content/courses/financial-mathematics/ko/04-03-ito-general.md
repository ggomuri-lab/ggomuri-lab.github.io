:::note Why \(\mathbb E\big[\int_0^t\alpha^2\,ds\big]<\infty\) matters
이 조건이 없으면 Itô integral이 well defined가 아닐 수 있다. 다음을 생각하자.

$$
\int_0^t\frac{W(s)}{s}\,dW(s).
$$

\(W(s)/s\)는 adapted이지만 Fubini에 의해

$$
\mathbb E\Big[\int_0^t\Big(\frac{W(s)}{s}\Big)^2ds\Big]=\int_0^ts^{-2}\,\mathbb E[W^2(s)]\,ds=\int_0^t\frac1s\,ds=\infty .
$$
:::

:::note The expectation of \(\int\alpha^2\) for a simple process
\(0=t_0<t_1<\dots<t_{M+1}\), \(\alpha(t)=\sum_{i=0}^{M}\alpha(t_i)\mathbf 1_{[t_i,t_{i+1})}(t)\)라 하자. 그러면

$$
\mathbb E\Big[\int_0^t\alpha^2(s)\,ds\Big]=\sum_{i=0}^{M}\mathbb E[\alpha^2(t_i)]\,\big(t\wedge t_{i+1}-t\wedge t_i\big).
$$
:::

:::note Why adaptedness matters
각 \(i\)에 대해 \(\alpha(t_i)\)는 \(W(t\wedge t_{i+1})-W(t\wedge t_i)\)와 independent이다. \(t\le t_i\)이면 증분이 \(0\)이다. \(t>t_i\)이면 증분은 \(W(t\wedge t_{i+1})-W(t_i)\)로 \(\mathcal F(t_i)\)와 independent이고, \(\alpha(t_i)\)는 \(\mathcal F(t_i)\)-measurable이다. 따라서

$$
\mathbb E\big[\alpha(t_i)\big(W(t\wedge t_{i+1})-W(t\wedge t_i)\big)\big]=\mathbb E[\alpha(t_i)]\;\mathbb E\big[W(t\wedge t_{i+1})-W(t\wedge t_i)\big]=0 .
$$
:::

:::def Extension of the Itô integral
\([0,T]\times\Omega\) 위의 process \(\alpha\)에 대해

$$
\|\alpha\|_{L^2([0,T])}:=\Big(\mathbb E\Big[\int_0^T\alpha^2(s)\,ds\Big]\Big)^{1/2}.
$$

라 하자. Itô isometry에 의해 simple adapted \(\alpha\)에서는

$$
\Big\|\int_0^T\alpha\,dW\Big\|_{L^2(\Omega)}=\|\alpha\|_{L^2([0,T])} .
$$

\(L^2(\Omega)\)는 **complete**이다: 모든 Cauchy sequence가 수렴한다. \(\alpha\)를 \(\|\alpha\|_{L^2([0,T])}<\infty\)인 adapted process(simple일 필요 없음), \(\alpha_n\)을 \(\|\alpha_n-\alpha\|_{L^2([0,T])}\to0\)인 adapted simple process라 하자. isometry에 의해 \(\int_0^t\alpha_n\,dW\)는 \(L^2(\Omega)\)에서 Cauchy이므로 다음을 만족하는 \(X(t)\)가 있다.

$$
\Big\|\int_0^t\alpha_n\,dW-X(t)\Big\|_{L^2}\to0 .
$$

\(\int_0^t\alpha(s)\,dW(s):=X(t)\)로 정의한다.
:::

:::thm 4.1.6 Properties for general integrands
\(\alpha\)가 \(\mathcal F(t)\)에 adapted이고 \(\mathbb E\big[\int_0^T\alpha^2\,ds\big]<\infty\), \(X(t)=\int_0^t\alpha\,dW\)라 하자.

1. \(X(t)\)는 \(\mathcal F(t)\)에 대한 martingale이고, \(t\le T\)에서 \(\mathbb E[X(t)]=0\).
2. (Itô isometry) \(\operatorname{Var}\Big(\int_0^T\alpha\,dW\Big)=\mathbb E\Big[\int_0^T\alpha^2(s)\,ds\Big]\).
3. (Quadratic variation) \(t\le T\)에서 \([X,X]_t=\int_0^t\alpha^2(s)\,ds\).
:::

:::note Quadratic variation and variance
quadratic variation은 각 path에 의존하는 결과이고, variance는 quadratic variation의 모든 path에 걸친 평균이다. 즉 2와 3에서

$$
\operatorname{Var}(X(t))=\mathbb E\big[[X,X]_t\big].
$$
:::
