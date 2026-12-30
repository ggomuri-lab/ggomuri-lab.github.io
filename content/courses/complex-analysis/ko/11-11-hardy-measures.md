:::def Definition (harmonic Hardy space)
\(u\in h^p(\mathbb D)\)란 \(u\)가 \(\mathbb D\)에서 harmonic이고

$$
\|u\|_p:=\sup_{0\le r<1}\|u_r\|_p<\infty
$$

인 것이다 (\(\mathbb T\) 위에서의 \(p\)-norm). \(h^p(\mathbb D)\)를 **harmonic Hardy space**라 한다.
:::

\(1\le p\le\infty\)에서 \(h^p(\mathbb D)\)는 normed linear space이다. \(f\in L^p(\mathbb T)\Rightarrow\|P[f]\|_p\le\|f\|_p\)이므로 \(P:L^p(\mathbb T)\to h^p(\mathbb D)\)는 norm-decreasing이다.

:::def Definition
\(M(\mathbb T)\) = \(\mathbb T\) 위의 모든 complex Borel measure, \(\|\mu\|\) = \(\mu\)의 total variation \((=|\mu|(\mathbb T))\).
:::

:::note Well-known
\(C(\mathbb T)^*=M(\mathbb T)\), **isometrically** (정확하게 일치). 일반적으로 \(X\)가 locally compact Hausdorff이면 \(C_0(X)^*=M(X)\)이다: 각 \(\Lambda\)에 대해 \(\Lambda g=\int_Xg\,d\mu\) \((g\in C_0(X))\), \(\|\Lambda\|=\|\mu\|\)인 \(\mu\)가 유일하게 있다.
:::

:::def Definition (Poisson integral of a measure)

$$
P[\mu](z)=\int_{\mathbb T}P(z,e^{it})\,d\mu(e^{it}),\qquad z\in\mathbb D,\qquad P(z,e^{it})=\frac{1-|z|^2}{|e^{it}-z|^2}.
$$
:::

\(P[\mu]\in h(\mathbb D)\)이다. Theorem 11.7과 같은 논법이다 (\(P(z,e^{it})\)는 \(z\)의 holomorphic function의 real part이고 \(|\mu|(\mathbb T)<\infty\)).

:::fix 교정
노트는 \(P[\mu]=\int P\,\mu(e^{it})\,d\sigma\) \((d\sigma=dt/2\pi)\)로 적어 \(\mu\)를 density function처럼 썼다. 일반 measure는 density가 없으므로 \(d\mu\)로 integrate해야 한다.
:::

:::thm Lemma
\(P[\mu]=0\)이면 \(\mu=0\)이다.
:::

:::proof
\(u=P[\mu]\), \(f\in C(\mathbb T)\), \(d\sigma=dt/2\pi\)라 하자. 모든 \(0<r<1\)에서 Fubini's theorem과 \(P_r(\theta-t)=P_r(t-\theta)\)에 의해

$$
0=\int_{\mathbb T}f\,u_r\,d\sigma=\int_{\mathbb T}\int_{\mathbb T}f(\theta)P(re^{i\theta},e^{it})\,d\mu(e^{it})\,d\sigma(\theta)=\int_{\mathbb T}P[f](re^{it})\,d\mu(e^{it}).
$$

\(v_r(e^{it})=P[f](re^{it})\)라 하자. 그러면 \(r\uparrow1\)일 때 \(v_r\to f\)이고 \(|v_r|\le\sup|f|\), \(|\mu|(\mathbb T)<\infty\)이다. LDCT에 의해

$$
\int_{\mathbb T}v_r\,d\mu\to\int_{\mathbb T}f\,d\mu=0 .
$$

따라서 모든 \(f\in C(\mathbb T)\)에서 \(\int f\,d\mu=0\)이고 duality에 의해 \(\mu=0\)이다. ∎
:::

:::fix 교정
노트에는 \(v_r\to f\) as \(r\downarrow0\)으로 적혀 있다. boundary로 가는 것은 \(r\uparrow1\)이다.
:::

:::thm Theorem
(1) \(P:M(\mathbb T)\to h^1(\mathbb D)\)는 isometric isomorphism이다.

(2) \(1<p\le\infty\)에서 \(P:L^p(\mathbb T)\to h^p(\mathbb D)\)는 isometric isomorphism이다.
:::

:::proof (1) onto
필요한 것: isometry ("\(\ge\)" 방향)와 onto. \(u\in h^1(\mathbb D)\)라 하고 \(C(\mathbb T)\) 위의 bounded linear functional을 다음과 같이 정의한다.

$$
\Lambda_rg=\int_{\mathbb T}g\,u_r\,d\sigma\qquad(0\le r<1).
$$

그러면 \(\|\Lambda_r\|=\sup\{|\Lambda_rg|:g\in C(\mathbb T),\ |g|\le1\}=\int|u_r|\,d\sigma=\|u_r\|_1\le\|u\|_1\) (uniformly bounded)이다. \(C(\mathbb T)\)는 separable (\(\mathbb T\)는 compact metric space)이므로 Theorem 11.29에 의해 \(r_j\uparrow1\)이 있어

$$
\Lambda g:=\lim_{j\to\infty}\int_{\mathbb T}g\,u_{r_j}\,d\sigma
$$

가 모든 \(g\in C(\mathbb T)\)에서 존재하고 \(\Lambda\in C(\mathbb T)^*\), \(\|\Lambda\|\le\|u\|_1\)이다. duality에 의해 \(\|\mu\|\le\|u\|_1\), \(\int g\,d\mu=\Lambda g\)인 \(\mu\in M(\mathbb T)\)가 유일하게 있다.

\(z\in\mathbb D\)를 고정하고 \(g=P(z,\cdot)\in C(\mathbb T)\)를 넣으면

$$
P[\mu](z)=\lim_{j\to\infty}\int_{\mathbb T}P(z,e^{it})\,u_{r_j}(e^{it})\,\frac{dt}{2\pi}=\lim_{j\to\infty}P[u_{r_j}](z)=\lim_{j\to\infty}u_{r_j}(z)=u(z).
$$

따라서 \(u=P[\mu]\), 즉 \(P\)는 onto이다.
:::

:::note 보충
\(P[u_{r_j}]=u_{r_j}\)는 11.9 (1)에서 나온다 (\(u_{r_j}\in h(\mathbb D)\cap C(\bar{\mathbb D})\)). 노트는 11.16으로 적었다.
:::

:::proof (1) isometry
일반적으로 \(\|P[\mu]\|_1\le\|\mu\|\)이다 (\(\|P[f]\|_1\le\|f\|_1\)의 measure version, Theorem 11.16; \(d\mu=f\,d\sigma\)이면 \(\|\mu\|=\|f\|_1\)). \(\|\mu\|\le\|u\|_1=\|P[\mu]\|_1\)와 합치면

$$
\|P[\mu]\|_1=\|\mu\| .
$$

one-to-one은 위의 Lemma. ∎
:::

:::proof (2)
(1)과 같은 방법에서 \(C(\mathbb T)^*=M(\mathbb T)\) 대신 \(L^q(\mathbb T)^*=L^p(\mathbb T)\) \(\big(\tfrac1p+\tfrac1q=1,\ 1\le q<\infty\big)\)를 쓴다. \(L^q(\mathbb T)\)는 separable이다. ∎
:::

:::fix 교정
노트는 "\((L^p)^*=L^q\) \((1<p\le\infty)\)"라고 적었다. \(p=\infty\)에서는 \((L^\infty)^*\ne L^1\)이다. 필요한 방향은 \((L^q)^*=L^p\)이다.
:::

:::note Remark: 양의 harmonic function
\(u\ge0\), \(u\in h(\mathbb D)\)라 하자. mean value property에 의해

$$
\|u_r\|_1=\int_0^{2\pi}|u_r(e^{it})|\,\frac{dt}{2\pi}=u_r(0)=u(0)<\infty\qquad\forall r\in(0,1).
$$

따라서 \(u\in h^1(\mathbb D)\), \(\|u\|_1=u(0)\)이고 \(\mathbb D\)에서 \(P[\mu]=u\)인 \(\mu\in M(\mathbb T)\)가 유일하게 있다. 또한 \(\mu\ge0\)이다 (positive linear functional \(\Rightarrow\) positive measure).
:::
