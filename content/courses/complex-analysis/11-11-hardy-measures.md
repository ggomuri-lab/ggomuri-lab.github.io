---
chapter: Chapter 11. Harmonic Functions
title: 11.11 Harmonic Hardy Spaces and Poisson Integrals of Measures
---
:::def Definition (harmonic Hardy space)
\(u\in h^p(\mathbb D)\) iff \(u\) is harmonic on \(\mathbb D\) and

$$
\|u\|_p:=\sup_{0\le r<1}\|u_r\|_p<\infty
$$

(\(\mathbb T\) 위에서의 \(p\)-norm). \(h^p(\mathbb D)\) is called the **harmonic Hardy space**.
:::

For \(1\le p\le\infty\), \(h^p(\mathbb D)\) is a normed linear space. Recall that \(f\in L^p(\mathbb T)\Rightarrow\|P[f]\|_p\le\|f\|_p\), so \(P:L^p(\mathbb T)\to h^p(\mathbb D)\) is norm-decreasing.

:::def Definition
\(M(\mathbb T)\) = all complex Borel measures on \(\mathbb T\), with \(\|\mu\|\) = total variation of \(\mu\) \((=|\mu|(\mathbb T))\).
:::

:::note Well-known
\(C(\mathbb T)^*=M(\mathbb T)\), **isometrically** (정확하게 일치). 일반적으로 \(X\)가 locally compact Hausdorff이면 \(C_0(X)^*=M(X)\)이다: 각 \(\Lambda\)에 대해 \(\Lambda g=\int_Xg\,d\mu\) \((g\in C_0(X))\), \(\|\Lambda\|=\|\mu\|\)인 \(\mu\)가 유일하게 있다.
:::

:::def Definition (Poisson integral of a measure)

$$
P[\mu](z)=\int_{\mathbb T}P(z,e^{it})\,d\mu(e^{it}),\qquad z\in\mathbb D,\qquad P(z,e^{it})=\frac{1-|z|^2}{|e^{it}-z|^2}.
$$
:::

\(P[\mu]\in h(\mathbb D)\), by the same argument as in Theorem 11.7 (\(P(z,e^{it})\) is the real part of a holomorphic function of \(z\), and \(|\mu|(\mathbb T)<\infty\)).

:::fix 교정
노트는 \(P[\mu]=\int P\,\mu(e^{it})\,d\sigma\) \((d\sigma=dt/2\pi)\)로 적어 \(\mu\)를 density function처럼 썼다. 일반 measure는 density가 없으므로 \(d\mu\)로 integrate해야 한다.
:::

:::thm Lemma
If \(P[\mu]=0\), then \(\mu=0\).
:::

:::proof
Let \(u=P[\mu]\), \(f\in C(\mathbb T)\), \(d\sigma=dt/2\pi\). For all \(0<r<1\), by Fubini's theorem and \(P_r(\theta-t)=P_r(t-\theta)\),

$$
0=\int_{\mathbb T}f\,u_r\,d\sigma=\int_{\mathbb T}\int_{\mathbb T}f(\theta)P(re^{i\theta},e^{it})\,d\mu(e^{it})\,d\sigma(\theta)=\int_{\mathbb T}P[f](re^{it})\,d\mu(e^{it}).
$$

Let \(v_r(e^{it})=P[f](re^{it})\). Then \(v_r\to f\) as \(r\uparrow1\), and \(|v_r|\le\sup|f|\) with \(|\mu|(\mathbb T)<\infty\). By LDCT,

$$
\int_{\mathbb T}v_r\,d\mu\to\int_{\mathbb T}f\,d\mu=0 .
$$

So \(\int f\,d\mu=0\) for every \(f\in C(\mathbb T)\), and by duality \(\mu=0\). ∎
:::

:::fix 교정
노트에는 \(v_r\to f\) as \(r\downarrow0\)으로 적혀 있다. boundary로 가는 것은 \(r\uparrow1\)이다.
:::

:::thm Theorem
(1) \(P:M(\mathbb T)\to h^1(\mathbb D)\) is an isometric isomorphism.

(2) For \(1<p\le\infty\), \(P:L^p(\mathbb T)\to h^p(\mathbb D)\) is an isometric isomorphism.
:::

:::proof (1) onto
필요한 것: isometry ("\(\ge\)" 방향)와 onto. Let \(u\in h^1(\mathbb D)\) and define bounded linear functionals on \(C(\mathbb T)\) by

$$
\Lambda_rg=\int_{\mathbb T}g\,u_r\,d\sigma\qquad(0\le r<1).
$$

Then \(\|\Lambda_r\|=\sup\{|\Lambda_rg|:g\in C(\mathbb T),\ |g|\le1\}=\int|u_r|\,d\sigma=\|u_r\|_1\le\|u\|_1\) (uniformly bounded). \(C(\mathbb T)\) is separable (\(\mathbb T\) is a compact metric space), so by Theorem 11.29 there are \(r_j\uparrow1\) such that

$$
\Lambda g:=\lim_{j\to\infty}\int_{\mathbb T}g\,u_{r_j}\,d\sigma
$$

exists for all \(g\in C(\mathbb T)\), with \(\Lambda\in C(\mathbb T)^*\), \(\|\Lambda\|\le\|u\|_1\). By duality there is a unique \(\mu\in M(\mathbb T)\) with \(\|\mu\|\le\|u\|_1\) and \(\int g\,d\mu=\Lambda g\).

Fix \(z\in\mathbb D\) and take \(g=P(z,\cdot)\in C(\mathbb T)\):

$$
P[\mu](z)=\lim_{j\to\infty}\int_{\mathbb T}P(z,e^{it})\,u_{r_j}(e^{it})\,\frac{dt}{2\pi}=\lim_{j\to\infty}P[u_{r_j}](z)=\lim_{j\to\infty}u_{r_j}(z)=u(z).
$$

So \(u=P[\mu]\): \(P\) is onto.
:::

:::note 보충
\(P[u_{r_j}]=u_{r_j}\)는 11.9 (1)에서 나온다 (\(u_{r_j}\in h(\mathbb D)\cap C(\bar{\mathbb D})\)). 노트는 11.16으로 적었다.
:::

:::proof (1) isometry
In general \(\|P[\mu]\|_1\le\|\mu\|\) (measure version of \(\|P[f]\|_1\le\|f\|_1\), Theorem 11.16; if \(d\mu=f\,d\sigma\) then \(\|\mu\|=\|f\|_1\)). Together with \(\|\mu\|\le\|u\|_1=\|P[\mu]\|_1\),

$$
\|P[\mu]\|_1=\|\mu\| .
$$

One-to-one은 위의 Lemma. ∎
:::

:::proof (2)
(1)과 같은 방법에서 \(C(\mathbb T)^*=M(\mathbb T)\) 대신 \(L^q(\mathbb T)^*=L^p(\mathbb T)\) \(\big(\tfrac1p+\tfrac1q=1,\ 1\le q<\infty\big)\)를 쓴다. \(L^q(\mathbb T)\)는 separable이다. ∎
:::

:::fix 교정
노트는 "\((L^p)^*=L^q\) \((1<p\le\infty)\)"라고 적었다. \(p=\infty\)에서는 \((L^\infty)^*\ne L^1\)이다. 필요한 방향은 \((L^q)^*=L^p\)이다.
:::

:::note Remark: 양의 harmonic function
Let \(u\ge0\), \(u\in h(\mathbb D)\). By the mean value property,

$$
\|u_r\|_1=\int_0^{2\pi}|u_r(e^{it})|\,\frac{dt}{2\pi}=u_r(0)=u(0)<\infty\qquad\forall r\in(0,1).
$$

So \(u\in h^1(\mathbb D)\), \(\|u\|_1=u(0)\), and there is a unique \(\mu\in M(\mathbb T)\) with \(P[\mu]=u\) on \(\mathbb D\). Moreover \(\mu\ge0\) (positive linear functional \(\Rightarrow\) positive measure).
:::
