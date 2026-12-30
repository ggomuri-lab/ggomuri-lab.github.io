---
chapter: Chapter 9. Fourier Transforms
title: 9.1 Formal Properties
---
:::def 9.1
From now on \(m\) is Lebesgue measure on \(\mathbb R\) divided by \(\sqrt{2\pi}\):

$$
\int_{-\infty}^{\infty}f(x)\,dm(x)=\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}f(x)\,dx .
$$

Accordingly \(\|f\|_p=\big(\int|f|^p\,dm\big)^{1/p}\) \((1\le p<\infty)\) and

$$
(f*g)(x)=\int_{-\infty}^{\infty}f(x-y)\,g(y)\,dm(y).
$$

\(L^p\) means \(L^p(\mathbb R)\), and \(C_0\) is the space of continuous functions on \(\mathbb R\) which vanish at infinity: \(f(x_n)\to0\) for **every** sequence with \(|x_n|\to\infty\).

For \(f\in L^1\), the **Fourier transform** of \(f\) is

$$
\hat f(t)=\int_{-\infty}^{\infty}f(x)\,e^{-itx}\,dm(x)\qquad(t\in\mathbb R).
$$
:::

:::fix 교정
노트는 \(C_0\)를 "\(x_n\to\infty\)이고 \(f(x_n)\to0\)인 수열이 **존재**한다"로 설명했는데, \(|x_n|\to\infty\)인 **모든** 수열에 대한 조건이다. \(\hat f\)의 정의의 \(dx\)는 9.1의 \(dm(x)\)이다.
:::

:::thm 9.2
Let \(f\in L^1\) and \(\alpha,\lambda\in\mathbb R\).

1. (a) If \(g(x)=f(x)e^{i\alpha x}\), then \(\hat g(t)=\hat f(t-\alpha)\).
2. (b) If \(g(x)=f(x-\alpha)\), then \(\hat g(t)=\hat f(t)e^{-i\alpha t}\).
3. (c) If \(g\in L^1\) and \(h=f*g\), then \(\hat h(t)=\hat f(t)\,\hat g(t)\).
4. (d) If \(g(x)=\overline{f(-x)}\), then \(\hat g(t)=\overline{\hat f(t)}\).
5. (e) If \(g(x)=f(x/\lambda)\) and \(\lambda>0\), then \(\hat g(t)=\lambda\hat f(\lambda t)\).
6. (f) If \(g(x)=-ixf(x)\) and \(g\in L^1\), then \(\hat f\) is differentiable and \(\hat f'(t)=\hat g(t)\).
:::

:::proof (a), (b), (c)
(a), (b) are immediate from the definition. (c) Since \(\int\!\!\int|f(x-y)g(y)|\,dm(x)\,dm(y)=\|f\|_1\|g\|_1<\infty\), Fubini applies, and by the translation invariance of \(m\)

$$
\hat h(t)=\int\Big(\int f(x-y)e^{-it(x-y)}\,dm(x)\Big)g(y)e^{-ity}\,dm(y)=\hat f(t)\,\hat g(t).
$$

So the Fourier transform turns multiplication by a character into translation, and convolutions into pointwise products.
:::

:::proof (d), (e)
(d) With \(k=-x\),

$$
\hat g(t)=\int\overline{f(-x)}\,e^{-itx}\,dm(x)=\int\overline{f(k)}\,e^{itk}\,dm(k)=\overline{\int f(k)e^{-itk}\,dm(k)}=\overline{\hat f(t)}.
$$

(e) With \(x=\lambda k\),

$$
\hat g(t)=\int f(x/\lambda)e^{-itx}\,dm(x)=\lambda\int f(k)e^{-it\lambda k}\,dm(k)=\lambda\hat f(\lambda t).
$$
:::

:::proof (f)
For \(s\ne t\),

$$
\frac{\hat f(s)-\hat f(t)}{s-t}=\int f(x)\,e^{-itx}\,\varphi(x,s-t)\,dm(x),\qquad\varphi(x,u)=\frac{e^{-ixu}-1}{u}.
$$

Here

$$
|\varphi(x,u)|=\frac{2\,|\sin(ux/2)|}{|u|}\le|x|,
$$

and \(\varphi(x,u)\to-ix\) as \(u\to0\). So the integrand is dominated by \(|xf(x)|\in L^1\), and by the LDCT

$$
\lim_{s\to t}\frac{\hat f(s)-\hat f(t)}{s-t}=\int-ix\,f(x)\,e^{-itx}\,dm(x)=\hat g(t).\quad∎
$$
:::

:::fix 교정
노트의 Note ①은 \(|\varphi(x,u)|\le1\)로 시작하는데 실제 계산 결과와 맞는 상계는 \(\le|x|\)이다.
:::
