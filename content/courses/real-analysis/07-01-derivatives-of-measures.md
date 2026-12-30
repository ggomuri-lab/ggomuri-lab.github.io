---
chapter: Chapter 7. Differentiation
title: 7.1 Derivatives of Measures
---
Recall the Radon–Nikodym theorem: if \(\mu\) is positive \(\sigma\)-finite, \(\lambda\) complex and \(\lambda\ll\mu\), there is a unique \(g\in L^1(\mu)\) with \(d\lambda=g\,d\mu\), that is, \(d\lambda/d\mu=g\). How is this derivative related to differentiation? For instance, with \(x=g(y)\), \(g\in C^1\) increasing,

$$
\int_Xf(x)\,dx=\int_Yf(g(y))\,d(g(y))=\int_Yf(g(y))\,g'(y)\,dy .
$$

:::thm 7.1
Let \(\mu\) be a complex Borel measure on \(\mathbb R\), \(f(x)=\mu((-\infty,x))\), \(x\in\mathbb R\), \(A\in\mathbb C\), and \(m\) Lebesgue measure. The following are equivalent.

1. (a) \(f\) is differentiable at \(x\) and \(f'(x)=A\).
2. (b) For every \(\varepsilon>0\) there is \(\delta>0\) with \(\Big|\dfrac{\mu(I)}{m(I)}-A\Big|<\varepsilon\) for every open segment \(I\) containing \(x\) of length less than \(\delta\).
:::

:::def 7.2 Symmetric derivative
Theorem 7.1 suggests that "the derivative of \(\mu\) at \(x\)" is \(\lim\mu(I)/m(I)\) as the length of \(I\) tends to \(0\). Accordingly, on \(\mathbb R^k\) let \(B(x,r)=\{y:|y-x|<r\}\) (Euclidean metric), \(m\) Lebesgue measure, and for a complex measure \(\mu\) let

$$
(Q_r\mu)(x)=\frac{\mu(B(x,r))}{m(B(x,r))}.
$$

The **symmetric derivative** of \(\mu\) at \(x\) is

$$
(D\mu)(x)=\lim_{r\to0}(Q_r\mu)(x),
$$

if the limit exists.
:::

:::fix 교정
노트는 Def 7.2의 식을 \(|\mu(I)|/|m(I)|\)로 적었다. 절댓값 없이 \(\mu(I)/m(I)\)이다.
:::

:::def Maximal function
For \(\mu\ge0\),

$$
(M\mu)(x)=\sup_{0<r<\infty}(Q_r\mu)(x).
$$

For a complex Borel measure \(\mu\), \(M\mu\) is by definition \(M|\mu|\). We study \(D\mu\) by means of \(M\mu\).
:::

:::fix 교정
노트는 complex measure에서 "\(M\mu=\) total variation \(|\mu|\)"라고 적었다. \(M\mu\)는 함수이고, \(M|\mu|\)를 뜻한다.
:::

:::thm
\(M\mu:\mathbb R^k\to[0,\infty]\) is lower semicontinuous, hence measurable.
:::

:::proof
Let \(\mu\ge0\), \(\lambda>0\), \(E=\{M\mu>\lambda\}\) and \(x\in E\). There are \(r>0\) and \(t>\lambda\) with \(\mu(B(x,r))=t\,m(B(x,r))\), and there is \(\delta>0\) with \((r+\delta)^k<r^kt/\lambda\). If \(|y-x|<\delta\), then \(B(x,r)\subset B(y,r+\delta)\). Since \(m\) is translation invariant and \(m(B(y,cr))=c^k\,m(B(y,r))\),

$$
\mu(B(y,r+\delta))\ge t\,m(B(x,r))=t\Big(\frac{r}{r+\delta}\Big)^km(B(y,r+\delta))>\lambda\,m(B(y,r+\delta)).
$$

So \(B(x,\delta)\subset E\). Hence \(E\) is open. ∎
:::

:::fix 교정
노트의 중간 식 \(\mu(B(y,r+\delta))\ge t\,m(B(y,r+\delta))\)는 성립하지 않는다. 포함 관계가 주는 것은 \(\ge t\,m(B(x,r))\)이다. 마지막 결론의 \(B(y,\delta)\subset E\)는 \(B(x,\delta)\subset E\)이다.
:::
