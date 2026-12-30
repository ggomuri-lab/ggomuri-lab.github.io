:::def Definition 10.34 (chains and cycles)
\(\gamma_1,\dots,\gamma_n\)을 \(\mathbb C\)의 path라 하자. **chain** \(\Gamma=\gamma_1\dot+\gamma_2\dot+\cdots\dot+\gamma_n\)은 다음으로 정의한다.

$$
\int_\Gamma f(z)\,dz=\sum_{j=1}^n\int_{\gamma_j}f(z)\,dz\qquad\forall f\in C(K),\quad K=\gamma_1^*\cup\dots\cup\gamma_n^*=\Gamma^* .
$$

각 \(\gamma_j\)가 closed이면 \(\Gamma\)를 **cycle**이라 한다. 모든 \(f\in C(\Gamma_1^*\cup\Gamma_2^*)\)에서 \(\int_{\Gamma_1}f=\int_{\Gamma_2}f\)이면 두 chain이 같다 (\(\Gamma_1=\Gamma_2\)).
:::

:::thm Theorem 10.35 (Cauchy's formula, global)
\(f\in H(\Omega)\)이고 \(\Gamma\)를 \(\Omega^c\)에서 \(\operatorname{Ind}_\Gamma=0\)인 \(\Omega\) 안의 cycle이라 하자 (직관적으로 \(\Gamma\) 안에 \(\Omega\)의 구멍이 없다). 그러면

$$
f(z)\operatorname{Ind}_\Gamma(z)=\frac{1}{2\pi i}\int_\Gamma\frac{f(w)}{w-z}\,dw\qquad(z\in\Omega\setminus\Gamma^*)
$$

그리고

$$
\int_\Gamma f(z)\,dz=0 .
$$
:::

:::proof Step 1. \(h(z)=\frac{1}{2\pi i}\int_\Gamma g(z,w)\,dw\)는 holomorphic
\(g(z,w)=\dfrac{f(w)-f(z)}{w-z}\) \((w\ne z)\), \(g(z,z)=f'(z)\)라 정의한다. Lemma 10.29에 의해 \(g\in C(\Omega\times\Omega)\)이다. 다음과 같이 두자.

$$
h(z)=\frac{1}{2\pi i}\int_\Gamma g(z,w)\,dw\qquad(z\in\Omega).
$$

\(g\)는 \(\Omega\times\Omega\)의 compact subset에서 uniformly continuous이고 \(\Gamma^*\)는 \(\Omega\)의 compact subset이다. \(\Omega\)에서 \(z_n\to z\)이면 \(|(z_n,w)-(z,w)|=|z_n-z|\)이므로 \(w\in\Gamma^*\)에 대해 uniformly \(g(z_n,w)\to g(z,w)\)이다. 따라서 \(h(z_n)\to h(z)\), 즉 \(h\in C(\Omega)\)이다.

triangle \(\Delta\subset\Omega\)에 대해 Fubini에 의해 (\(g\) continuous, compact set)

$$
\int_{\partial\Delta}h(z)\,dz=\frac{1}{2\pi i}\int_\Gamma\Big(\int_{\partial\Delta}g(z,w)\,dz\Big)dw=0\qquad(\text{by Theorem 10.13}).
$$

Morera's theorem에 의해 \(h\in H(\Omega)\)이다.
:::

:::proof Step 2. \(h\)는 \(0\)인 entire function으로 extend된다
\(z\notin\Gamma^*\)이면

$$
h(z)=\frac{1}{2\pi i}\int_\Gamma\frac{f(w)}{w-z}\,dw-f(z)\operatorname{Ind}_\Gamma(z).
$$

\(\Omega_1=\{z\in\mathbb C\setminus\Gamma^*:\operatorname{Ind}_\Gamma(z)=0\}\supseteq\Omega^c\)라 하고

$$
\psi(z)=\frac{1}{2\pi i}\int_\Gamma\frac{f(w)}{w-z}\,dw .
$$

라 두자. 그러면 \(\psi\in H(\Omega_1)\)이고 \(\Omega\cap\Omega_1\)에서 \(h=\psi\)이며

$$
|\psi(z)|\le\frac{1}{2\pi}\int_\Gamma\frac{|f(w)|}{|w-z|}\,|dw|\le\frac{1}{2\pi}\sup_{\Gamma^*}|f|\cdot\frac{1}{\operatorname{dist}(\Gamma^*,z)}\cdot\ell(\Gamma^*)\;\to0\quad(|z|\to\infty).
$$

\(\Omega\)에서 \(H=h\), \(\Omega_1\)에서 \(H=\psi\)라 정의한다. \(\Omega\cup\Omega_1=\mathbb C\)이므로 \(H\)는 entire이다. \(\mathbb C\setminus\Gamma^*\)의 unbounded component는 \(\Omega_1\)에 들어 있고 (Theorem 10.10에 의해 거기서 \(\operatorname{Ind}_\Gamma=0\)), \(\Omega^c\subset\Omega_1\)이다. 따라서 \(|z|\to\infty\)일 때 \(|H(z)|=|\psi(z)|\to0\)이다 (unbounded component 쪽에서는 \(H=\psi\)). 그러므로 \(H\)는 bounded entire function이고, Liouville에 의해 constant, 따라서 \(H\equiv0\)이다. 이로써 formula를 얻는다. ∎
:::

:::proof \(\int_\Gamma f=0\)
\(a\in\Omega\setminus\Gamma^*\), \(F(z)=(z-a)f(z)\)라 하자. formula에 의해

$$
\frac{1}{2\pi i}\int_\Gamma f(z)\,dz=\frac{1}{2\pi i}\int_\Gamma\frac{F(z)}{z-a}\,dz=F(a)\operatorname{Ind}_\Gamma(a)=0
$$

(\(F(a)=0\)). ∎
:::

:::thm Corollary
\(\Gamma_1,\Gamma_2\)를 \(\Omega^c\)에서 \(\operatorname{Ind}_{\Gamma_1}=\operatorname{Ind}_{\Gamma_2}\)인 \(\Omega\) 안의 cycle이라 하자. 그러면 모든 \(f\in H(\Omega)\)에서 \(\int_{\Gamma_1}f\,dz=\int_{\Gamma_2}f\,dz\)이다.
:::

:::proof
\(\Gamma=\Gamma_1-\Gamma_2\), \(z_0\in\Omega\setminus\Gamma^*\)라 하자. 그러면

$$
\int_\Gamma f(z)\,dz=\int_\Gamma\frac{f(z)(z-z_0)}{z-z_0}\,dz=2\pi i\,\big(f(z_0)(z_0-z_0)\big)\operatorname{Ind}_\Gamma(z_0)=0
$$

(인덱스 값에 상관없이 0). 따라서 \(\int_{\Gamma_1}f=\int_{\Gamma_2}f\)이다. ∎
:::

:::ex Example (hole)
\(\Omega\)에 구멍이 있고 \(\gamma_1,\gamma_2\)가 모두 그 구멍을 한 번 감싸면 \(\operatorname{Ind}_{\gamma_1}=\operatorname{Ind}_{\gamma_2}\) on \(\Omega^c\)이므로

$$
\int_{\gamma_1}f\,dz=\int_{\gamma_2}f\,dz .
$$

\(\gamma_1\) 위의 integral을 직접 계산하기는 일반적으로 매우 어렵지만, 그 안에 circle이나 rectangle 같은 쉬운 path가 있으면 바꿔서 계산할 수 있다.

**Q.** 언제 \(\Omega^c\)에서 \(\operatorname{Ind}_{\gamma_1}=\operatorname{Ind}_{\gamma_2}\)인가? — \(\gamma_1\sim\gamma_2\) (\(\Omega\)에서 **homotopic**)일 때.
:::

:::note 보충
\(\Omega\) 안에서 homotopic하면 winding number가 같다. 역은 일반적으로 성립하지 않으므로 sufficient condition이다.
:::
