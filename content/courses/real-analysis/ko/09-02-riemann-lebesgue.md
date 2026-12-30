:::note Remark 9.3
9.2(b)에 의해 \(\big(f(x+\alpha)-f(x)\big)/\alpha\)의 Fourier transform은

$$
\hat f(t)\,\frac{e^{it\alpha}-1}{\alpha}\to it\,\hat f(t)\qquad(\alpha\to0).
$$

따라서 \(f'\)의 transform은 \(it\hat f(t)\)일 것으로 기대된다. \(f,f'\in L^1\)이고 \(f(x)=\int_{-\infty}^xf'(y)\,dy\)이면 integration by parts에 의해 성립한다.
:::

:::thm 9.5
\(\mathbb R\) 위의 function \(f\)와 \(y\in\mathbb R\)에 대해 \(f_y(x)=f(x-y)\) (\(f\)의 translate)라 하자. \(1\le p<\infty\), \(f\in L^p\)이면 \(y\mapsto f_y\)는 \(\mathbb R\)에서 \(L^p\)로의 uniformly continuous map이다.
:::

:::thm 9.6
\(f\in L^1\)이면 \(\hat f\in C_0\)이고 \(\|\hat f\|_\infty\le\|f\|_1\)이다.
:::

:::proof Boundedness and continuity
모든 \(t\)에서 \(|\hat f(t)|\le\int|f(x)e^{-itx}|\,dm(x)=\|f\|_1\)이다. \(t_n\to t\)라 하면

$$
|\hat f(t_n)-\hat f(t)|\le\int|f(x)|\,\big|e^{-it_nx}-e^{-itx}\big|\,dm(x),
$$

이고 integrand는 \(2|f(x)|\) 이하이다. LDCT에 의해 \(0\)으로 간다. 따라서 \(\hat f\)는 continuous이다.
:::

:::proof Vanishing at infinity
\(e^{i\pi}=-1\)이므로

$$
\hat f(t)=-\int f(x)\,e^{-it(x+\pi/t)}\,dm(x)=-\int f(x-\pi/t)\,e^{-itx}\,dm(x).
$$

따라서

$$
2\hat f(t)=\int e^{-itx}\big(f(x)-f(x-\pi/t)\big)\,dm(x),
$$

이고 \(2|\hat f(t)|\le\|f-f_{\pi/t}\|_1\)이다. Theorem 9.5에 의해 \(t\to\pm\infty\)일 때 우변은 \(0\)으로 간다. ∎
:::

:::fix 교정
노트의 "\(e^{\pi}=-1\)"은 \(e^{i\pi}=-1\)이다.
:::
