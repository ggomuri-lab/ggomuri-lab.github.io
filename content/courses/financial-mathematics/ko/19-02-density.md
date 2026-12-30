\(t\ge0\)와 구간 \(I=(a,b)\)에 대해 cylinder set을 다음으로 정의한다.

$$
C(t;I)=\{\omega\in\Omega:W_t(\omega)\in I\}\in\mathcal F_t .
$$

\(\mathbb P\)와 equivalent이고 모든 measurable \(f\)에 대해 다음을 만족하는 measure \(\mathbb Q\)를 원한다.

$$
\int_\Omega f(W_t)\,d\mathbb P=\int_\Omega f(X_t)\,d\mathbb Q=\int_\Omega f(W_t+\theta t)\,d\mathbb Q .
$$

\(f=\mathbf 1_I\)를 넣으면 \(\mathbb P(C(t;I))=\mathbb Q(C(t;I-\theta t))\), 즉

$$
\mathbb Q(C(t;I))=\mathbb P(C(t;I+\theta t)).
$$

:::note The law of Brownian motion
\(p(\Delta t;x,y)=\dfrac{1}{\sqrt{2\pi\Delta t}}e^{-(x-y)^2/2\Delta t}\), \(0=t_0<\dots<t_n=t\), \(\Delta t_j=t_j-t_{j-1}\)이라 하자. cylinder set에 대해

$$
\mathbb P\big(C(t_1,\dots,t_n;I_1,\dots,I_n)\big):=\int_{I_1}\!\cdots\!\int_{I_n}p(\Delta t_1;0,x_1)\,p(\Delta t_2;x_1,x_2)\cdots p(\Delta t_n;x_{n-1},x_n)\,dx_n\cdots dx_1,
$$

로 정의하고, Kolmogorov's extension theorem에 의해 이는 probability measure를 정한다.
:::

:::proof The density
\(W_t\)의 law에서 \(x=y+\theta t\)로 치환하면

$$
\mathbb Q(C(t;I))=\int_{a+\theta t}^{b+\theta t}\frac{e^{-x^2/2t}}{\sqrt{2\pi t}}\,dx=\int_a^b\frac{e^{-(y+\theta t)^2/2t}}{\sqrt{2\pi t}}\,dy\qquad(*)
$$

**Radon–Nikodym theorem.** \(\mu,\nu\)가 \(\sigma\)-finite이고 \(\nu\ll\mu\)이면, \(\nu(E)=\int_Ef\,d\mu\)인 nonnegative measurable \(f=\dfrac{d\nu}{d\mu}\)가 (a.e.) 유일하게 존재한다.

\(\mathbb Q\ll\mathbb P\)라 하고 \(L=d\mathbb Q/d\mathbb P\), \(L_t:=\mathbb E[L\mid\mathcal F_t]\)라 하며 \(L_t=\rho_t(W_t)\)라 가정하자. \(C(t;I)\in\mathcal F_t\)이므로

$$
\mathbb Q(C(t;I))=\int_{C(t;I)}L\,d\mathbb P=\int_{C(t;I)}L_t\,d\mathbb P=\int_a^b\rho_t(x)\,\frac{e^{-x^2/2t}}{\sqrt{2\pi t}}\,dx .
$$

\((*)\)와 비교하면 \(\rho_t(x)\,e^{-x^2/2t}=e^{-(x+\theta t)^2/2t}\)이므로

$$
\rho_t(x)=e^{-\theta x-\frac12\theta^2t},\qquad L_t=e^{-\theta W_t-\frac12\theta^2t}.
$$
:::

:::fix 교정
이 계산은 \(L_t\)의 **후보를 찾는** 과정이다. 노트는 cylinder set에서 \(\mathbb Q\ll\mathbb P\)가 바로 나온다고 했지만, 한 시점의 분포만으로는 알 수 없다. 또 "\(d\mathbb Q/d\mathbb P\)가 \(\mathcal F_t\)-measurable"이 아니라, \(\mathcal F_t\)의 집합에서는 \(L\)을 \(\mathbb E[L\mid\mathcal F_t]\)로 바꿔 적분할 수 있다는 것이 맞다.
:::

:::thm 19.1 Consistency
\(0\le s<t\)에서 \(\mathbb Q|_{\mathcal F_t}(A)=\int_AL_t\,d\mathbb P\)로 정의한다. 그러면 \(\big(\mathbb Q|_{\mathcal F_t}\big)\big|_{\mathcal F_s}=\mathbb Q|_{\mathcal F_s}\)이다.
:::

:::proof
\(A\in\mathcal F_s\)에 대해, conditional expectation의 정의와 \(L_t\)가 martingale이라는 사실에 의해

$$
\int_AL_t\,d\mathbb P=\int_A\mathbb E[L_t\mid\mathcal F_s]\,d\mathbb P=\int_AL_s\,d\mathbb P=\mathbb Q|_{\mathcal F_s}(A).\quad∎
$$
:::

:::fix 교정
노트는 이유를 "\(L_t\)가 \(\mathcal F_t\)-measurable이므로 \(\mathcal F_s\)-measurable"이라고 적었는데 일반적으로 성립하지 않는다. 필요한 것은 조건부 기댓값의 정의와 martingale 성질이다.
:::

:::def 19.2
\(L_t:=e^{-\theta W_t-\frac12\theta^2t}\)라 하자. 다음을 만족하는 probability measure \(\mathbb Q\)가 있다.

$$
\frac{d\mathbb Q}{d\mathbb P}\Big|_{\mathcal F_t}=L_t .
$$

finite horizon \([0,T]\)에서는 간단히 \(d\mathbb Q=L_T\,d\mathbb P\)이다.
:::
