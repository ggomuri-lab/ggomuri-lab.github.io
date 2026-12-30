:::def 9.1
이제부터 \(m\)은 \(\mathbb R\)의 Lebesgue measure를 \(\sqrt{2\pi}\)로 나눈 것이다.

$$
\int_{-\infty}^{\infty}f(x)\,dm(x)=\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}f(x)\,dx .
$$

이에 따라 \(\|f\|_p=\big(\int|f|^p\,dm\big)^{1/p}\) \((1\le p<\infty)\)이고

$$
(f*g)(x)=\int_{-\infty}^{\infty}f(x-y)\,g(y)\,dm(y).
$$

\(L^p\)는 \(L^p(\mathbb R)\)를 뜻하고, \(C_0\)는 무한대에서 사라지는 \(\mathbb R\)의 continuous function 공간이다: \(|x_n|\to\infty\)인 **모든** 수열에 대해 \(f(x_n)\to0\).

\(f\in L^1\)에 대해 \(f\)의 **Fourier transform**은

$$
\hat f(t)=\int_{-\infty}^{\infty}f(x)\,e^{-itx}\,dm(x)\qquad(t\in\mathbb R).
$$
:::

:::fix 교정
노트는 \(C_0\)를 "\(x_n\to\infty\)이고 \(f(x_n)\to0\)인 수열이 **존재**한다"로 설명했는데, \(|x_n|\to\infty\)인 **모든** 수열에 대한 조건이다. \(\hat f\)의 정의의 \(dx\)는 9.1의 \(dm(x)\)이다.
:::

:::thm 9.2
\(f\in L^1\), \(\alpha,\lambda\in\mathbb R\)라 하자.

1. (a) \(g(x)=f(x)e^{i\alpha x}\)이면 \(\hat g(t)=\hat f(t-\alpha)\).
2. (b) \(g(x)=f(x-\alpha)\)이면 \(\hat g(t)=\hat f(t)e^{-i\alpha t}\).
3. (c) \(g\in L^1\), \(h=f*g\)이면 \(\hat h(t)=\hat f(t)\,\hat g(t)\).
4. (d) \(g(x)=\overline{f(-x)}\)이면 \(\hat g(t)=\overline{\hat f(t)}\).
5. (e) \(g(x)=f(x/\lambda)\), \(\lambda>0\)이면 \(\hat g(t)=\lambda\hat f(\lambda t)\).
6. (f) \(g(x)=-ixf(x)\), \(g\in L^1\)이면 \(\hat f\)는 differentiable이고 \(\hat f'(t)=\hat g(t)\).
:::

:::proof (a), (b), (c)
(a), (b)는 정의에서 바로 나온다. (c) \(\int\!\!\int|f(x-y)g(y)|\,dm(x)\,dm(y)=\|f\|_1\|g\|_1<\infty\)이므로 Fubini를 쓸 수 있고, \(m\)의 translation invariance에 의해

$$
\hat h(t)=\int\Big(\int f(x-y)e^{-it(x-y)}\,dm(x)\Big)g(y)e^{-ity}\,dm(y)=\hat f(t)\,\hat g(t).
$$

즉 Fourier transform은 character의 곱을 translation으로, convolution을 pointwise product로 바꾼다.
:::

:::proof (d), (e)
(d) \(k=-x\)로 두면

$$
\hat g(t)=\int\overline{f(-x)}\,e^{-itx}\,dm(x)=\int\overline{f(k)}\,e^{itk}\,dm(k)=\overline{\int f(k)e^{-itk}\,dm(k)}=\overline{\hat f(t)}.
$$

(e) \(x=\lambda k\)로 두면

$$
\hat g(t)=\int f(x/\lambda)e^{-itx}\,dm(x)=\lambda\int f(k)e^{-it\lambda k}\,dm(k)=\lambda\hat f(\lambda t).
$$
:::

:::proof (f)
\(s\ne t\)이면

$$
\frac{\hat f(s)-\hat f(t)}{s-t}=\int f(x)\,e^{-itx}\,\varphi(x,s-t)\,dm(x),\qquad\varphi(x,u)=\frac{e^{-ixu}-1}{u}.
$$

여기서

$$
|\varphi(x,u)|=\frac{2\,|\sin(ux/2)|}{|u|}\le|x|,
$$

이고 \(u\to0\)이면 \(\varphi(x,u)\to-ix\)이다. 따라서 integrand는 \(|xf(x)|\in L^1\)에 dominated되고, LDCT에 의해

$$
\lim_{s\to t}\frac{\hat f(s)-\hat f(t)}{s-t}=\int-ix\,f(x)\,e^{-itx}\,dm(x)=\hat g(t).\quad∎
$$
:::

:::fix 교정
노트의 Note ①은 \(|\varphi(x,u)|\le1\)로 시작하는데 실제 계산 결과와 맞는 상계는 \(\le|x|\)이다.
:::
