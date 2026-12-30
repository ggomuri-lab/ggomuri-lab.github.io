:::thm Theorem 11.13 (converse of the mean value property)
\(u\in C(\Omega)\)이고, 모든 \(a\in\Omega\)에 대해 \(\bar D(a;r_n)\subset\Omega\)이며 \(r_n\to0\)인 sequence \(r_n=r_n(a)>0\)이 있어

$$
u(a)=\int_{-\pi}^{\pi}u(a+r_ne^{i\theta})\,\frac{d\theta}{2\pi}.
$$

라 하자. 그러면 \(u\in h(\Omega)\)이다.
:::

:::fix 교정
노트에는 \(r_n\to0\) 조건이 적혀 있지 않다. 증명에서 "충분히 큰 \(n\)"에 대해 작은 circle이 unit disc 안에 들어가야 하므로 필요하다.
:::

:::proof
\(\bar D(z_0;R)\subset\Omega\)를 고정한다. WLOG \(z_0=0\), \(R=1\), \(u\)는 real. 다음과 같이 두자.

$$
v=P[u^*]\in h(\mathbb D),\qquad u^*=u|_{\mathbb T},\qquad g=u-v .
$$

Theorem 11.8에 의해 \(g\)는 real이고 \(\bar{\mathbb D}\)에서 continuous이며 \(\mathbb T\)에서 \(g=0\)이다.

\(\mathbb D\)의 어떤 점에서 \(g>0\)이라 하자. \(E=\{z\in\bar{\mathbb D}:\ g\text{가 }z\text{에서 max}\}\)라 하자. \(E\)는 closed, bounded이고 \(\mathbb T\)에서 \(g=0\)이므로 \(E\subset\mathbb D\), 즉 \(\mathbb D\) 안의 compact set이다. \(|a|\)가 최대인 \(a\in E\)를 택한다 (최대 반경). 그러면 모든 \(z\in E\)에서 \(|z|\le|a|<1\)이다.

큰 \(n\)에 대해 \(u\)의 mean value property (가정)와 \(v\)의 것 (harmonic)에 의해

$$
\int_{-\pi}^{\pi}g(a+r_ne^{it})\,\frac{dt}{2\pi}=g(a)
\quad\Longrightarrow\quad
\int_{-\pi}^{\pi}\big[g(a)-g(a+r_ne^{it})\big]\frac{dt}{2\pi}=0 .
$$

integrand는 continuous이고 \(\ge0\)이므로 (\(a\)는 \(g\)의 max point) 모든 \(t\)에서 \(g(a+r_ne^{it})=g(a)\)이다. 따라서 모든 \(t\)에서 \(a+r_ne^{it}\in E\)이다. 그런데 어떤 \(t\)에서는 \(|a+r_ne^{it}|>|a|\)이므로 contradiction이다.

따라서 \(\mathbb D\)에서 \(g\le0\)이다. 마찬가지로 \(g\ge0\)이다. 그러므로 \(g=0\), \(\mathbb D\)에서 \(u=v\)이고 \(u\)는 \(\mathbb D\)에서 harmonic이다. ∎
:::
