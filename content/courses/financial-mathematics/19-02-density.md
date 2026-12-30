---
chapter: Chapter 19. Girsanov's Theorem
title: 19.2 Finding the Density
---
For \(t\ge0\) and an interval \(I=(a,b)\) define the cylinder set

$$
C(t;I)=\{\omega\in\Omega:W_t(\omega)\in I\}\in\mathcal F_t .
$$

We want a measure \(\mathbb Q\) equivalent to \(\mathbb P\) such that for every measurable \(f\)

$$
\int_\Omega f(W_t)\,d\mathbb P=\int_\Omega f(X_t)\,d\mathbb Q=\int_\Omega f(W_t+\theta t)\,d\mathbb Q .
$$

Taking \(f=\mathbf 1_I\) gives \(\mathbb P(C(t;I))=\mathbb Q(C(t;I-\theta t))\), that is,

$$
\mathbb Q(C(t;I))=\mathbb P(C(t;I+\theta t)).
$$

:::note The law of Brownian motion
Let \(p(\Delta t;x,y)=\dfrac{1}{\sqrt{2\pi\Delta t}}e^{-(x-y)^2/2\Delta t}\), \(0=t_0<\dots<t_n=t\), \(\Delta t_j=t_j-t_{j-1}\). For cylinder sets,

$$
\mathbb P\big(C(t_1,\dots,t_n;I_1,\dots,I_n)\big):=\int_{I_1}\!\cdots\!\int_{I_n}p(\Delta t_1;0,x_1)\,p(\Delta t_2;x_1,x_2)\cdots p(\Delta t_n;x_{n-1},x_n)\,dx_n\cdots dx_1,
$$

and by Kolmogorov's extension theorem this defines a probability measure.
:::

:::proof The density
By the law of \(W_t\), substituting \(x=y+\theta t\),

$$
\mathbb Q(C(t;I))=\int_{a+\theta t}^{b+\theta t}\frac{e^{-x^2/2t}}{\sqrt{2\pi t}}\,dx=\int_a^b\frac{e^{-(y+\theta t)^2/2t}}{\sqrt{2\pi t}}\,dy\qquad(*)
$$

**Radon–Nikodym theorem.** If \(\mu,\nu\) are \(\sigma\)-finite and \(\nu\ll\mu\), there is a unique (a.e.) nonnegative measurable \(f=\dfrac{d\nu}{d\mu}\) with \(\nu(E)=\int_Ef\,d\mu\).

Suppose \(\mathbb Q\ll\mathbb P\), let \(L=d\mathbb Q/d\mathbb P\) and \(L_t:=\mathbb E[L\mid\mathcal F_t]\), and assume \(L_t=\rho_t(W_t)\). Since \(C(t;I)\in\mathcal F_t\),

$$
\mathbb Q(C(t;I))=\int_{C(t;I)}L\,d\mathbb P=\int_{C(t;I)}L_t\,d\mathbb P=\int_a^b\rho_t(x)\,\frac{e^{-x^2/2t}}{\sqrt{2\pi t}}\,dx .
$$

Comparing with \((*)\), \(\rho_t(x)\,e^{-x^2/2t}=e^{-(x+\theta t)^2/2t}\), so

$$
\rho_t(x)=e^{-\theta x-\frac12\theta^2t},\qquad L_t=e^{-\theta W_t-\frac12\theta^2t}.
$$
:::

:::fix 교정
이 계산은 \(L_t\)의 **후보를 찾는** 과정이다. 노트는 cylinder set에서 \(\mathbb Q\ll\mathbb P\)가 바로 나온다고 했지만, 한 시점의 분포만으로는 알 수 없다. 또 "\(d\mathbb Q/d\mathbb P\)가 \(\mathcal F_t\)-measurable"이 아니라, \(\mathcal F_t\)의 집합에서는 \(L\)을 \(\mathbb E[L\mid\mathcal F_t]\)로 바꿔 적분할 수 있다는 것이 맞다.
:::

:::thm 19.1 Consistency
For \(0\le s<t\) define \(\mathbb Q|_{\mathcal F_t}(A)=\int_AL_t\,d\mathbb P\). Then \(\big(\mathbb Q|_{\mathcal F_t}\big)\big|_{\mathcal F_s}=\mathbb Q|_{\mathcal F_s}\).
:::

:::proof
For \(A\in\mathcal F_s\), by the definition of conditional expectation and since \(L_t\) is a martingale,

$$
\int_AL_t\,d\mathbb P=\int_A\mathbb E[L_t\mid\mathcal F_s]\,d\mathbb P=\int_AL_s\,d\mathbb P=\mathbb Q|_{\mathcal F_s}(A).\quad∎
$$
:::

:::fix 교정
노트는 이유를 "\(L_t\)가 \(\mathcal F_t\)-measurable이므로 \(\mathcal F_s\)-measurable"이라고 적었는데 일반적으로 성립하지 않는다. 필요한 것은 조건부 기댓값의 정의와 martingale 성질이다.
:::

:::def 19.2
Let \(L_t:=e^{-\theta W_t-\frac12\theta^2t}\). There is a probability measure \(\mathbb Q\) with

$$
\frac{d\mathbb Q}{d\mathbb P}\Big|_{\mathcal F_t}=L_t .
$$

On a finite horizon \([0,T]\), simply \(d\mathbb Q=L_T\,d\mathbb P\).
:::
