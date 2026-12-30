---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.16 The Global Cauchy Theorem
---
:::def Definition 10.34 (chains and cycles)
Let \(\gamma_1,\dots,\gamma_n\) be paths in \(\mathbb C\). The **chain** \(\Gamma=\gamma_1\dot+\gamma_2\dot+\cdots\dot+\gamma_n\) is defined by

$$
\int_\Gamma f(z)\,dz=\sum_{j=1}^n\int_{\gamma_j}f(z)\,dz\qquad\forall f\in C(K),\quad K=\gamma_1^*\cup\dots\cup\gamma_n^*=\Gamma^* .
$$

If each \(\gamma_j\) is closed, \(\Gamma\) is a **cycle**. Two chains are equal, \(\Gamma_1=\Gamma_2\), if \(\int_{\Gamma_1}f=\int_{\Gamma_2}f\) for all \(f\in C(\Gamma_1^*\cup\Gamma_2^*)\).
:::

:::thm Theorem 10.35 (Cauchy's formula, global)
Let \(f\in H(\Omega)\) and let \(\Gamma\) be a cycle in \(\Omega\) with \(\operatorname{Ind}_\Gamma=0\) on \(\Omega^c\) (intuitively, no hole of \(\Omega\) inside \(\Gamma\)). Then

$$
f(z)\operatorname{Ind}_\Gamma(z)=\frac{1}{2\pi i}\int_\Gamma\frac{f(w)}{w-z}\,dw\qquad(z\in\Omega\setminus\Gamma^*)
$$

and

$$
\int_\Gamma f(z)\,dz=0 .
$$
:::

:::proof Step 1. \(h(z)=\frac{1}{2\pi i}\int_\Gamma g(z,w)\,dw\) is holomorphic
Define \(g(z,w)=\dfrac{f(w)-f(z)}{w-z}\) \((w\ne z)\), \(g(z,z)=f'(z)\). By Lemma 10.29, \(g\in C(\Omega\times\Omega)\). Put

$$
h(z)=\frac{1}{2\pi i}\int_\Gamma g(z,w)\,dw\qquad(z\in\Omega).
$$

\(g\) is uniformly continuous on compact subsets of \(\Omega\times\Omega\) and \(\Gamma^*\) is a compact subset of \(\Omega\). If \(z_n\to z\) in \(\Omega\), then \(|(z_n,w)-(z,w)|=|z_n-z|\), so \(g(z_n,w)\to g(z,w)\) uniformly for \(w\in\Gamma^*\). Hence \(h(z_n)\to h(z)\): \(h\in C(\Omega)\).

For a triangle \(\Delta\subset\Omega\), by Fubini (\(g\) continuous, compact sets),

$$
\int_{\partial\Delta}h(z)\,dz=\frac{1}{2\pi i}\int_\Gamma\Big(\int_{\partial\Delta}g(z,w)\,dz\Big)dw=0\qquad(\text{by Theorem 10.13}).
$$

By Morera's theorem, \(h\in H(\Omega)\).
:::

:::proof Step 2. \(h\) extends to an entire function which is \(0\)
Note that for \(z\notin\Gamma^*\),

$$
h(z)=\frac{1}{2\pi i}\int_\Gamma\frac{f(w)}{w-z}\,dw-f(z)\operatorname{Ind}_\Gamma(z).
$$

Let \(\Omega_1=\{z\in\mathbb C\setminus\Gamma^*:\operatorname{Ind}_\Gamma(z)=0\}\supseteq\Omega^c\) and

$$
\psi(z)=\frac{1}{2\pi i}\int_\Gamma\frac{f(w)}{w-z}\,dw .
$$

Then \(\psi\in H(\Omega_1)\), \(h=\psi\) on \(\Omega\cap\Omega_1\), and

$$
|\psi(z)|\le\frac{1}{2\pi}\int_\Gamma\frac{|f(w)|}{|w-z|}\,|dw|\le\frac{1}{2\pi}\sup_{\Gamma^*}|f|\cdot\frac{1}{\operatorname{dist}(\Gamma^*,z)}\cdot\ell(\Gamma^*)\;\to0\quad(|z|\to\infty).
$$

Define \(H=h\) on \(\Omega\) and \(H=\psi\) on \(\Omega_1\). Since \(\Omega\cup\Omega_1=\mathbb C\), \(H\) is entire. The unbounded component of \(\mathbb C\setminus\Gamma^*\) lies in \(\Omega_1\) (\(\operatorname{Ind}_\Gamma=0\) there, by Theorem 10.10), and \(\Omega^c\subset\Omega_1\). So \(|H(z)|=|\psi(z)|\to0\) as \(|z|\to\infty\) (unbounded component 쪽에서는 \(H=\psi\)). Thus \(H\) is a bounded entire function; by Liouville it is constant, hence \(H\equiv0\). This gives the formula. ∎
:::

:::proof \(\int_\Gamma f=0\)
Let \(a\in\Omega\setminus\Gamma^*\) and \(F(z)=(z-a)f(z)\). By the formula,

$$
\frac{1}{2\pi i}\int_\Gamma f(z)\,dz=\frac{1}{2\pi i}\int_\Gamma\frac{F(z)}{z-a}\,dz=F(a)\operatorname{Ind}_\Gamma(a)=0
$$

(\(F(a)=0\)). ∎
:::

:::thm Corollary
Let \(\Gamma_1,\Gamma_2\) be cycles in \(\Omega\) with \(\operatorname{Ind}_{\Gamma_1}=\operatorname{Ind}_{\Gamma_2}\) on \(\Omega^c\). Then \(\int_{\Gamma_1}f\,dz=\int_{\Gamma_2}f\,dz\) for all \(f\in H(\Omega)\).
:::

:::proof
Let \(\Gamma=\Gamma_1-\Gamma_2\) and \(z_0\in\Omega\setminus\Gamma^*\). Then

$$
\int_\Gamma f(z)\,dz=\int_\Gamma\frac{f(z)(z-z_0)}{z-z_0}\,dz=2\pi i\,\big(f(z_0)(z_0-z_0)\big)\operatorname{Ind}_\Gamma(z_0)=0
$$

(인덱스 값에 상관없이 0). Hence \(\int_{\Gamma_1}f=\int_{\Gamma_2}f\). ∎
:::

:::ex Example (hole)
\(\Omega\)에 구멍이 있고 \(\gamma_1,\gamma_2\)가 모두 그 구멍을 한 번 감싸면 \(\operatorname{Ind}_{\gamma_1}=\operatorname{Ind}_{\gamma_2}\) on \(\Omega^c\)이므로

$$
\int_{\gamma_1}f\,dz=\int_{\gamma_2}f\,dz .
$$

\(\gamma_1\) 위의 integral을 직접 계산하기는 일반적으로 매우 어렵지만, 그 안에 circle이나 rectangle 같은 쉬운 path가 있으면 바꿔서 계산할 수 있다.

**Q.** When is \(\operatorname{Ind}_{\gamma_1}=\operatorname{Ind}_{\gamma_2}\) on \(\Omega^c\)? — If \(\gamma_1\sim\gamma_2\) (**homotopic** in \(\Omega\)).
:::

:::note 보충
\(\Omega\) 안에서 homotopic하면 winding number가 같다. 역은 일반적으로 성립하지 않으므로 sufficient condition이다.
:::
