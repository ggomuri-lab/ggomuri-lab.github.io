\(\mathcal F(t)\)를 Brownian motion \(W\)의 filtration이라 하자.

:::thm 3.2.8
Brownian motion \(W\)는 martingale이다.
:::

:::proof
\(W(t)\sim N(0,t)\)이므로

$$
\mathbb E|W(t)|=\frac{1}{\sqrt{2\pi t}}\int_{\mathbb R}|x|\,e^{-\frac{x^2}{2t}}\,dx<\infty .
$$

\(s<t\)에서 \(W(t)-W(s)\)는 \(\mathcal F(s)\)와 independent이고 \(W(s)\)는 \(\mathcal F(s)\)-measurable이므로

$$
\mathbb E[W(t)\mid\mathcal F(s)]=\mathbb E[W(t)-W(s)\mid\mathcal F(s)]+W(s)=\mathbb E[W(t)-W(s)]+W(s)=W(s).\quad∎
$$
:::

:::fix 교정
노트는 그 이유를 "\(W(t)-W(s)\perp W(s)\)"라고 적었다. 필요한 것은 증분이 \(\mathcal F(s)\) 전체와 independent라는 것이다.
:::

:::ex 3.2.9
\(W^2(t)-t\)가 martingale임을 보여라.
:::

:::proof
\(\mathbb E[W^2(t)]=\operatorname{Var}(W(t))=t\)이므로 \(\mathbb E|W^2(t)-t|\le\mathbb E[W^2(t)]+t=2t<\infty\)이다. 이는 \(\mathcal F(t)\)-measurable이다. \(s<t\)이면

$$
\mathbb E[W^2(t)-W^2(s)\mid\mathcal F(s)]=\mathbb E\big[(W(t)-W(s))^2+2W(s)(W(t)-W(s))\mid\mathcal F(s)\big]=\mathbb E\big[(W(t)-W(s))^2\big]=t-s .
$$

따라서

$$
\mathbb E[W^2(t)-t\mid\mathcal F(s)]=(t-s)+W^2(s)-t=W^2(s)-s.\quad∎
$$
:::

:::fix 교정
노트의 첫 전개에는 \(-2W(s)(W(t)-W(s))\)로 되어 있는데 부호는 \(+\)이다. 이 항의 조건부 기댓값이 \(0\)이라 결론은 같다.
:::

:::note Constant mean as a test
martingale의 평균은 상수이다. 이 성질로 어떤 process가 martingale이 **아님**을 쉽게 보일 수 있다: \(\mathbb E[W^2(t)]=t\)이므로 \(W^2(t)\)는 martingale이 아니다. 그러나 평균이 상수라는 것만으로 martingale임이 증명되지는 않는다.
:::

:::ex 3.2.12 The exponential martingale
모든 \(\alpha\)에 대해 \(e^{\alpha W(t)-\frac12\alpha^2t}\)가 martingale임을 보여라.
:::

:::proof
\(Z\sim N(\mu,\sigma^2)\)이면 \(\mathbb E[e^{uZ}]=e^{\mu u+\frac12\sigma^2u^2}\)임을 상기하자. \(s<t\)이면

$$
\mathbb E[e^{\alpha W(t)}\mid\mathcal F(s)]=e^{\alpha W(s)}\,\mathbb E\big[e^{\alpha(W(t)-W(s))}\mid\mathcal F(s)\big]=e^{\alpha W(s)}\,e^{\frac12\alpha^2(t-s)},
$$

따라서

$$
\mathbb E\big[e^{\alpha W(t)-\frac12\alpha^2t}\mid\mathcal F(s)\big]=e^{\alpha W(s)-\frac12\alpha^2s}.\quad∎
$$
:::

:::note Converse
\(X\)가 adapted이고 path가 continuous이며 \(X(0)=0\)이라 하자. 모든 \(\alpha\)에 대해 \(e^{\alpha X(t)-\frac12\alpha^2t}\)가 martingale이면 \(X\)는 Brownian motion이다.
:::

:::fix 교정
노트의 역명제에는 \(X(0)=0\)이 빠져 있다. 예를 들어 \(X=W+1\)은 \(e^{\alpha}\)배가 될 뿐이라 여전히 martingale이지만 Brownian motion이 아니다.
:::
