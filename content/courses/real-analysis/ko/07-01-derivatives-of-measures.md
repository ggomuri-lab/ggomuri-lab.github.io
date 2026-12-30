Radon–Nikodym 정리를 떠올리자: \(\mu\)가 positive \(\sigma\)-finite, \(\lambda\)가 complex이고 \(\lambda\ll\mu\)이면 \(d\lambda=g\,d\mu\), 즉 \(d\lambda/d\mu=g\)인 \(g\in L^1(\mu)\)가 유일하게 있다. 이 derivative는 미분과 어떤 관계인가? 예를 들어 \(x=g(y)\), \(g\in C^1\) increasing이면

$$
\int_Xf(x)\,dx=\int_Yf(g(y))\,d(g(y))=\int_Yf(g(y))\,g'(y)\,dy .
$$

:::thm 7.1
\(\mu\)를 \(\mathbb R\) 위의 complex Borel measure, \(f(x)=\mu((-\infty,x))\), \(x\in\mathbb R\), \(A\in\mathbb C\), \(m\)을 Lebesgue measure라 하자. 다음은 동치이다.

1. (a) \(f\)는 \(x\)에서 differentiable이고 \(f'(x)=A\).
2. (b) 모든 \(\varepsilon>0\)에 대해, 길이가 \(\delta\)보다 작고 \(x\)를 포함하는 모든 open segment \(I\)에서 \(\Big|\dfrac{\mu(I)}{m(I)}-A\Big|<\varepsilon\)인 \(\delta>0\)가 있다.
:::

:::def 7.2 Symmetric derivative
Theorem 7.1은 "\(x\)에서 \(\mu\)의 derivative"가 \(I\)의 길이가 \(0\)으로 갈 때의 \(\lim\mu(I)/m(I)\)임을 시사한다. 이에 따라 \(\mathbb R^k\)에서 \(B(x,r)=\{y:|y-x|<r\}\) (Euclidean metric), \(m\)을 Lebesgue measure라 하고 complex measure \(\mu\)에 대해

$$
(Q_r\mu)(x)=\frac{\mu(B(x,r))}{m(B(x,r))}.
$$

\(x\)에서 \(\mu\)의 **symmetric derivative**는 극한이 존재할 때

$$
(D\mu)(x)=\lim_{r\to0}(Q_r\mu)(x),
$$
:::

:::fix 교정
노트는 Def 7.2의 식을 \(|\mu(I)|/|m(I)|\)로 적었다. 절댓값 없이 \(\mu(I)/m(I)\)이다.
:::

:::def Maximal function
\(\mu\ge0\)에 대해

$$
(M\mu)(x)=\sup_{0<r<\infty}(Q_r\mu)(x).
$$

complex Borel measure \(\mu\)에 대해서는 \(M\mu\)를 \(M|\mu|\)로 정의한다. \(M\mu\)를 써서 \(D\mu\)를 조사한다.
:::

:::fix 교정
노트는 complex measure에서 "\(M\mu=\) total variation \(|\mu|\)"라고 적었다. \(M\mu\)는 함수이고, \(M|\mu|\)를 뜻한다.
:::

:::thm
\(M\mu:\mathbb R^k\to[0,\infty]\)는 lower semicontinuous이고 따라서 measurable이다.
:::

:::proof
\(\mu\ge0\), \(\lambda>0\), \(E=\{M\mu>\lambda\}\), \(x\in E\)라 하자. \(\mu(B(x,r))=t\,m(B(x,r))\)인 \(r>0\), \(t>\lambda\)가 있고, \((r+\delta)^k<r^kt/\lambda\)인 \(\delta>0\)가 있다. \(|y-x|<\delta\)이면 \(B(x,r)\subset B(y,r+\delta)\)이다. \(m\)이 translation invariant이고 \(m(B(y,cr))=c^k\,m(B(y,r))\)이므로

$$
\mu(B(y,r+\delta))\ge t\,m(B(x,r))=t\Big(\frac{r}{r+\delta}\Big)^km(B(y,r+\delta))>\lambda\,m(B(y,r+\delta)).
$$

즉 \(B(x,\delta)\subset E\)이다. 따라서 \(E\)는 open이다. ∎
:::

:::fix 교정
노트의 중간 식 \(\mu(B(y,r+\delta))\ge t\,m(B(y,r+\delta))\)는 성립하지 않는다. 포함 관계가 주는 것은 \(\ge t\,m(B(x,r))\)이다. 마지막 결론의 \(B(y,\delta)\subset E\)는 \(B(x,\delta)\subset E\)이다.
:::
