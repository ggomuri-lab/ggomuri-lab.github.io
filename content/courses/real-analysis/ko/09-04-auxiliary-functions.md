다음과 같이 둔다.

$$
H(t)=e^{-|t|},\qquad h_\lambda(x)=\int_{-\infty}^{\infty}H(\lambda t)\,e^{itx}\,dm(t)\qquad(\lambda>0).
$$

간단한 계산으로

$$
h_\lambda(x)=\sqrt{\frac{2}{\pi}}\,\frac{\lambda}{\lambda^2+x^2},\qquad\int_{-\infty}^{\infty}h_\lambda(x)\,dm(x)=1 .
$$

\(0<H(t)\le1\)이고 \(\lambda\to0\)이면 \(H(\lambda t)\to1\)이다.

:::fix 교정
노트는 \(\int h_\lambda(x)\,dx=1\)이라고 적었는데 \(\int h_\lambda\,dm=1\)이다(\(dx\)로 적분하면 \(\sqrt{2\pi}\)).
:::

:::thm Proposition 9.8
\(f\in L^1\)이면

$$
(f*h_\lambda)(x)=\int_{-\infty}^{\infty}H(\lambda t)\,\hat f(t)\,e^{ixt}\,dm(t).
$$
:::

:::proof
Fubini에 의해

$$
(f*h_\lambda)(x)=\int f(x-y)\int H(\lambda t)\,e^{ity}\,dm(t)\,dm(y)=\int H(\lambda t)\int f(x-y)\,e^{ity}\,dm(y)\,dm(t),
$$

\(y\mapsto x-y\) 치환으로 안쪽 적분은 \(\hat f(t)e^{itx}\)가 된다. ∎
:::

:::thm 9.9
\(g\in L^\infty\)이고 \(g\)가 \(x\)에서 continuous이면

$$
\lim_{\lambda\to0}(g*h_\lambda)(x)=g(x).
$$
:::

:::proof
\(\int h_\lambda\,dm=1\)이므로

$$
(g*h_\lambda)(x)-g(x)=\int\big(g(x-y)-g(x)\big)h_\lambda(y)\,dm(y).
$$

\(h_\lambda(y)=\lambda^{-1}h_1(y/\lambda)\)이다. \(y=\lambda s\)로 두면

$$
(g*h_\lambda)(x)-g(x)=\int\big(g(x-\lambda s)-g(x)\big)h_1(s)\,dm(s).
$$

integrand는 \(2\|g\|_\infty h_1(s)\)에 dominated되고, \(g\)가 \(x\)에서 continuous이므로 \(\lambda\to0\)일 때 \(0\)으로 간다. LDCT를 적용한다. ∎
:::

:::thm 9.10
\(1\le p<\infty\), \(f\in L^p\)이면

$$
\lim_{\lambda\to0}\|f*h_\lambda-f\|_p=0.
$$
:::

:::proof
conjugate exponent \(q\)에 대해 \(h_\lambda\in L^q\)이므로 \((f*h_\lambda)(x)\)는 모든 \(x\)에서 정의된다. \(h_\lambda\,dm\)은 probability measure이고 \(s\mapsto s^p\)는 convex이므로 Jensen's inequality에 의해

$$
|(f*h_\lambda)(x)-f(x)|^p\le\int|f(x-y)-f(x)|^p\,h_\lambda(y)\,dm(y).
$$

\(x\)에 대해 적분하고 Fubini를 쓰면, \(f_y(x)=f(x-y)\)에 대해

$$
\|f*h_\lambda-f\|_p^p\le\int\|f_y-f\|_p^p\,h_\lambda(y)\,dm(y).
$$

\(g(y)=\|f_y-f\|_p^p\)는 bounded, continuous(Theorem 9.5)이고 \(g(0)=0\)이다. \(h_\lambda\)가 even이므로 우변은 \((g*h_\lambda)(0)\)이고, Theorem 9.9에 의해 \(g(0)=0\)으로 간다. ∎
:::
