:::def Definition 10.27
\(\Omega\)의 function sequence \(\{f_j\}\)가 **\(\Omega\)의 compact subset에서 \(f\)로 uniformly converge** (u.o.c.s.)한다는 것은, 모든 compact \(K\subset\Omega\)와 \(\varepsilon>0\)에 대해 \(N=N(K,\varepsilon)\)이 있어 모든 \(j>N\), \(z\in K\)에서 \(|f_j(z)-f(z)|<\varepsilon\)인 것이다.
:::

:::thm Theorem 10.28
\(f_1,f_2,\dots\in H(\Omega)\)이고 \(\Omega\)에서 \(f_j\to f\) u.o.c.s.라 하자. 그러면

(1) \(f\in H(\Omega)\),

(2) \(\Omega\)에서 \(f_j'\to f'\) u.o.c.s.
:::

:::proof (1)
uniform limit theorem에 의해 \(f\in C(\Omega)\)이다 (\(\because f_j\in H(\Omega)\Rightarrow f_j\in C(\Omega)\)). Cauchy's theorem에 의해 모든 triangle \(\Delta\subset\Omega\)에서

$$
0=\int_{\partial\Delta}f_j\,dz\;\longrightarrow\;\int_{\partial\Delta}f\,dz\qquad(\text{uniform convergence}),
$$

이므로 \(\int_{\partial\Delta}f\,dz=0\)이다. Morera's theorem에 의해 \(f\in H(\Omega)\)이다.
:::

:::proof (2)
closed disc만 보면 충분하다 (\(\because\) compact set은 유한 개의 disc로 덮인다). \(\bar D(a;2r)\subset\Omega\)인 \(a\), \(r>0\)를 잡는다. 모든 \(z_0\in\bar D(a;r)\)에 대해 \(\bar D(z_0;r)\subset\bar D(a;2r)\)이다. \(M_j=\max_{|z-a|=2r}|f_j-f|\)라 하자. Cauchy's estimate와 maximum modulus theorem에 의해

$$
|f_j'(z_0)-f'(z_0)|=|(f_j-f)'(z_0)|\le\frac1r\max_{|z-z_0|=r}|f_j(z)-f(z)|\le\frac1r\max_{|z-a|=2r}|f_j(z)-f(z)|=\frac{M_j}{r}\to0
$$

가 \(j\to\infty\)일 때 성립한다 (\(\because\) \(\partial D(a;2r)\)에서 \(f_j\to f\) uniformly). 따라서

$$
\max_{|z-a|\le r}|f_j'(z)-f'(z)|\to0,
$$

이므로 \(\bar D(a;r)\)에서, 그러므로 \(K\)에서 \(f_j'\to f'\) uniformly이다. ∎
:::

:::fix 교정
노트는 \(\bar D(a;r)\subset\Omega\)만 가정하고 radius \(2r\)인 circle을 쓴다. \(\bar D(a;2r)\subset\Omega\)가 되도록 \(r\)를 잡아야 한다.
:::
