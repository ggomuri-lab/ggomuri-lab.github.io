:::ex 4.1.7 Covariance of two integrals
\(f,g\)를 bounded piecewise continuous (deterministic) function, \(I(f)=\int_0^tf\,dW\), \(I(g)=\int_0^tg\,dW\)라 하자. \(\operatorname{Cov}(I(f),I(g))=\int_0^tfg\,ds\)임을 보여라.
:::

:::proof
Itô integral의 성질에 의해

$$
I(f)\sim N\Big(0,\int_0^tf^2ds\Big),\quad I(g)\sim N\Big(0,\int_0^tg^2ds\Big),\quad I(f+g)\sim N\Big(0,\int_0^t(f+g)^2ds\Big).
$$

한편으로

$$
\operatorname{Var}(I(f+g))=\operatorname{Var}(I(f))+\operatorname{Var}(I(g))+2\operatorname{Cov}(I(f),I(g)),
$$

다른 한편으로 isometry에 의해

$$
\operatorname{Var}(I(f+g))=\int_0^tf^2ds+\int_0^tg^2ds+2\int_0^tfg\,ds .
$$

둘을 비교하면 된다. ∎
:::

:::note 4.1.9 Deterministic integrands
deterministic \(f\in L^2(0,\infty)\)에 대해 \(\int_0^\infty f(s)\,dW(s)\)는 normal random variable이므로 평균과 분산을 계산할 수 있다. 또한

$$
\int_a^bf\,dW=\int\mathbf 1_{[a,b]}f\,dW,\qquad\int_a^bdW=W(b)-W(a).
$$
:::

:::fix 교정
노트에는 \(f\)의 조건이 없다. 정규분포라는 결론은 \(f\)가 deterministic(그리고 \(L^2\))일 때의 것이다.
:::

:::ex 4.1.12 The integral of W against itself
\(\mathcal F(t)=\sigma(W(s):0\le s\le t)\)라 하자. 다음을 보여라.

$$
\int_0^TW(t)\,dW(t)=\tfrac12W^2(T)-\tfrac12T .
$$
:::

:::proof Step 1. approximation
\(\mathbb E\big[\int_0^TW^2ds\big]=\int_0^Ts\,ds=\frac{T^2}{2}<\infty\)이므로 적분이 well defined이다. \(t_i=iT/n\)이라 하고

$$
\alpha_n(t):=\sum_{i=0}^{n-1}W(t_i)\,\mathbf 1_{[t_i,t_{i+1})}(t).
$$

\(\alpha_n\)은 adapted이다: \(t\in[t_i,t_{i+1})\)이면 \(\alpha_n(t)=W(t_i)\)는 \(\mathcal F(t_i)\)-measurable이고 \(\mathcal F(t_i)\subset\mathcal F(t)\)이다. 각 구간의 **왼쪽** 끝점을 쓴다는 것이 핵심이다. Fubini에 의해

$$
\mathbb E\Big[\int_0^T|W(t)-\alpha_n(t)|^2dt\Big]=\sum_{i=0}^{n-1}\int_{t_i}^{t_{i+1}}(t-t_i)\,dt=\frac n2\cdot\frac{T^2}{n^2}\to0 .
$$
:::

:::proof Step 2. the limit
$$
I_n(T)=\sum_{i=0}^{n-1}W(t_i)\big(W(t_{i+1})-W(t_i)\big)=\frac12\sum_{i=0}^{n-1}\big(W^2(t_{i+1})-W^2(t_i)\big)-\frac12\sum_{i=0}^{n-1}\big(W(t_{i+1})-W(t_i)\big)^2 .
$$

첫 합은 \(W^2(T)\)이고 둘째 합은 \(L^2\)에서 \(T\)로 간다. isometry에 의해 \(L^2(\Omega)\)에서 \(I_n(T)\to\int_0^TW\,dW\)이다. ∎
:::

:::fix 교정
노트는 마지막 극한을 "\(L^2([0,T])\)에서"라고 적었다. 적분값의 수렴은 \(L^2(\Omega)\)에서이다.
:::

:::note Not a Riemann–Stieltjes integral
이 예제는 Itô integral이 Riemann–Stieltjes integral과 다름을 보여준다. \(W\)가 미분가능하다면

$$
\int_0^TW\,dW=\int_0^TW(t)W'(t)\,dt=\tfrac12W^2(T).
$$

이 되겠지만 Brownian motion은 nowhere differentiable이다. 또 \(\frac12W^2(t)-\frac12t\)는 martingale이다. \(s\le t\)에 대해

$$
\mathbb E\big[\tfrac12W^2(t)-\tfrac12W^2(s)-\tfrac12t+\tfrac12s\mid\mathcal F(s)\big]=\tfrac12(t-s)-\tfrac12(t-s)=0 .
$$

finance에서 Itô integral을 쓰는 이유는 무엇인가? \(\alpha(t)\)가 자산의 position이고 \([0,T]\)가 trading 기간이면, position은 각 trading 구간의 **시작 시점**에 결정되기 때문이다.
:::

:::ex 4.1.14 An exponential moment
\(\beta<1/T\)에 대해 \(\mathbb E\Big[\exp\Big(\beta\int_0^TW\,dW\Big)\Big]=\dfrac{e^{-\beta T/2}}{\sqrt{1-\beta T}}\)임을 보여라.
:::

:::proof
$$
\mathbb E\Big[\exp\Big(\beta\int_0^TW\,dW\Big)\Big]=e^{-\beta T/2}\,\mathbb E\big[e^{\beta W^2(T)/2}\big]=\frac{e^{-\beta T/2}}{\sqrt{2\pi T}}\int_{\mathbb R}e^{-\frac12\left(\frac1T-\beta\right)x^2}dx=\frac{e^{-\beta T/2}}{\sqrt{1-\beta T}}.\quad∎
$$
:::
