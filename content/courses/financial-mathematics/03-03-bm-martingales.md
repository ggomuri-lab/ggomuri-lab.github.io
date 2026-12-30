---
chapter: Chapter 3. Brownian Motion
title: 3.2 Martingales from Brownian Motion
---
Let \(\mathcal F(t)\) be a filtration for the Brownian motion \(W\).

:::thm 3.2.8
The Brownian motion \(W\) is a martingale.
:::

:::proof
Since \(W(t)\sim N(0,t)\),

$$
\mathbb E|W(t)|=\frac{1}{\sqrt{2\pi t}}\int_{\mathbb R}|x|\,e^{-\frac{x^2}{2t}}\,dx<\infty .
$$

For \(s<t\), \(W(t)-W(s)\) is independent of \(\mathcal F(s)\), and \(W(s)\) is \(\mathcal F(s)\)-measurable, so

$$
\mathbb E[W(t)\mid\mathcal F(s)]=\mathbb E[W(t)-W(s)\mid\mathcal F(s)]+W(s)=\mathbb E[W(t)-W(s)]+W(s)=W(s).\quad∎
$$
:::

:::fix 교정
노트는 그 이유를 "\(W(t)-W(s)\perp W(s)\)"라고 적었다. 필요한 것은 증분이 \(\mathcal F(s)\) 전체와 independent라는 것이다.
:::

:::ex 3.2.9
Show that \(W^2(t)-t\) is a martingale.
:::

:::proof
\(\mathbb E|W^2(t)-t|\le\mathbb E[W^2(t)]+t=2t<\infty\), since \(\mathbb E[W^2(t)]=\operatorname{Var}(W(t))=t\). It is \(\mathcal F(t)\)-measurable. For \(s<t\),

$$
\mathbb E[W^2(t)-W^2(s)\mid\mathcal F(s)]=\mathbb E\big[(W(t)-W(s))^2+2W(s)(W(t)-W(s))\mid\mathcal F(s)\big]=\mathbb E\big[(W(t)-W(s))^2\big]=t-s .
$$

Therefore

$$
\mathbb E[W^2(t)-t\mid\mathcal F(s)]=(t-s)+W^2(s)-t=W^2(s)-s.\quad∎
$$
:::

:::fix 교정
노트의 첫 전개에는 \(-2W(s)(W(t)-W(s))\)로 되어 있는데 부호는 \(+\)이다. 이 항의 조건부 기댓값이 \(0\)이라 결론은 같다.
:::

:::note Constant mean as a test
A martingale has constant mean. This gives an easy way to show that a process is **not** a martingale: \(\mathbb E[W^2(t)]=t\), so \(W^2(t)\) is not a martingale. A constant mean does not, however, prove that a process is a martingale.
:::

:::ex 3.2.12 The exponential martingale
For every \(\alpha\), show that \(e^{\alpha W(t)-\frac12\alpha^2t}\) is a martingale.
:::

:::proof
Recall \(\mathbb E[e^{uZ}]=e^{\mu u+\frac12\sigma^2u^2}\) for \(Z\sim N(\mu,\sigma^2)\). For \(s<t\),

$$
\mathbb E[e^{\alpha W(t)}\mid\mathcal F(s)]=e^{\alpha W(s)}\,\mathbb E\big[e^{\alpha(W(t)-W(s))}\mid\mathcal F(s)\big]=e^{\alpha W(s)}\,e^{\frac12\alpha^2(t-s)},
$$

hence

$$
\mathbb E\big[e^{\alpha W(t)-\frac12\alpha^2t}\mid\mathcal F(s)\big]=e^{\alpha W(s)-\frac12\alpha^2s}.\quad∎
$$
:::

:::note Converse
Let \(X\) be adapted, with continuous paths and \(X(0)=0\). If \(e^{\alpha X(t)-\frac12\alpha^2t}\) is a martingale for every \(\alpha\), then \(X\) is a Brownian motion.
:::

:::fix 교정
노트의 역명제에는 \(X(0)=0\)이 빠져 있다. 예를 들어 \(X=W+1\)은 \(e^{\alpha}\)배가 될 뿐이라 여전히 martingale이지만 Brownian motion이 아니다.
:::
