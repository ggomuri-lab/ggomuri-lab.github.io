:::def Definition 14.5 (normal family)
\(\mathcal F\subset H(\Omega)\), \(\Omega\)는 region이라 하자. \(\mathcal F\)의 모든 sequence가 \(\Omega\)에서 u.o.c.s. converge하는 subsequence를 가지면 \(\mathcal F\)를 **normal**이라 한다.
:::

:::note Remark
limit function이 \(\mathcal F\)에 속할 필요는 없다.
:::

:::thm Theorem 14.6 (Montel)
\(\mathcal F\subset H(\Omega)\)가 \(\Omega\)의 각 compact subset에서 uniformly bounded이면 \(\mathcal F\)는 normal이다.
:::

:::proof
\(\Omega=\bigcup_nK_n\), \(K_n\subset\operatorname{Int}(K_{n+1})\)인 compact set \(K_n\)을 잡는다 (13.3). \(\operatorname{dist}(K_n,K_{n+1}^c)>0\)이므로 \(\delta_n<\tfrac12\operatorname{dist}(K_n,K_{n+1}^c)\)를 잡으면 모든 \(z\in K_n\)에서 \(\bar D(z;2\delta_n)\subset K_{n+1}\)이다. \(z\in K_n\), \(w\in D(z;\delta_n)\), \(f\in\mathcal F\), \(M_{n+1}=\sup_{f\in\mathcal F}\|f\|_{K_{n+1}}\)라 하자. Cauchy estimates에 의해

$$
|f(z)-f(w)|=\Big|\int_{[z,w]}f'(\zeta)\,d\zeta\Big|\le\sup_{\zeta\in[z,w]}|f'(\zeta)|\,|z-w|\le\frac{\|f\|_{K_{n+1}}}{\delta_n}|z-w|\le\frac{M_{n+1}}{\delta_n}|z-w| .
$$

따라서 \(\mathcal F\)는 각 compact set에서 equicontinuous이다. 각 \(K_n\)에 Arzelà–Ascoli를 적용하고 diagonal process를 쓰면, \(\mathcal F\)의 모든 sequence는 \(\Omega\)에서 u.o.c.s. converge하는 subsequence를 갖는다. ∎
:::

:::thm Theorem (Hurwitz)
\(\Omega\)가 region, \(f_n\in H(\Omega)\)가 zero free이고 \(\Omega\)에서 \(f_n\to f\) u.o.c.s.라 하자. 그러면 \(f\equiv0\)이거나 \(f\)는 \(\Omega\)에서 zero free이다.
:::

:::proof 보충 (노트에는 증명이 없다)
\(f\not\equiv0\)이고 \(f(a)=0\)이라 하자. \(f\)의 zero는 isolated이므로, \(a\) 둘레의 (disc가 \(\Omega\)에 들어가는) 원 \(\gamma\)에서 \(f\ne0\)인 것이 있다. \(\gamma^*\)에서 \(f_n'/f_n\to f'/f\) uniformly (10.28)이므로

$$
0=\frac{1}{2\pi i}\int_\gamma\frac{f_n'}{f_n}\,dz\;\to\;\frac{1}{2\pi i}\int_\gamma\frac{f'}{f}\,dz\ge1
$$

argument principle에 의해서이다. contradiction. ∎
:::

:::thm Corollary
\(\Omega\)가 region, \(f_n\in H(\Omega)\)가 one-to-one이고 \(\Omega\)에서 \(f_n\to f\) u.o.c.s.라 하자. 그러면 \(f\)는 constant이거나 one-to-one이다.
:::

:::proof
\(f\)가 nonconstant라 하고 \(z_1\ne z_2\)라 하자. \(z_2\notin\bar V\)이고 \(\Omega\setminus\bar V\)가 connected인 \(z_1\)의 작은 neighborhood \(V\)를 택한다. 그러면 \(\Omega\setminus\bar V\)에서 \(f-f(z_1)\not\equiv0\)이다 (아니면 identity theorem에 의해 \(f\)가 constant). Note:

1. \(\Omega\setminus\bar V\)에서 \(f_n-f_n(z_1)\to f-f(z_1)\) u.o.c.s.
2. \(f_n-f_n(z_1)\)은 \(\Omega\setminus\bar V\)에서 zero free이다: \(f_n(z_3)=f_n(z_1)\)이면 one-to-one이라 \(z_3=z_1\in V\).

Hurwitz에 의해 \(f-f(z_1)\)은 \(\Omega\setminus\bar V\)에서 zero free이다. 따라서 \(f(z_2)\ne f(z_1)\)이다. ∎
:::
