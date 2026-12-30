---
chapter: Chapter 11. Harmonic Functions
title: 11.10 Boundary Behavior of Poisson Integrals (Lp)
---
:::thm Theorem 11.16
Let \(1\le p\le\infty\), \(f\in L^p(\mathbb T)\), \(u=P[f]\), and \(u_r(z)=u(rz)\) for \(0\le r<1\).

(1) For \(1\le p\le\infty\): \(\|u_r\|_p\le\|f\|_p\).

(2) For \(1\le p<\infty\): \(\|u_r-f\|_p\to0\) as \(r\to1\).

(3) For \(f\in C(\mathbb T)\): \(\|u_r-f\|_\infty\to0\) as \(r\to1\).

(4) \(P[f]=0\Rightarrow f=0\) (so the Poisson integral is one-to-one, a.e.).
:::

:::proof (1)
By the Poisson integral formula,

$$
u_r(e^{i\theta})=\int_{-\pi}^{\pi}P_r(\theta-t)f(t)\,\frac{dt}{2\pi}=\int f\,d\mu,\qquad d\mu(t)=P_r(\theta-t)\,\frac{dt}{2\pi}
$$

(\(\mu\) is a probability measure). Since \(x\mapsto|x|^p\) is convex, by Jensen's inequality,

$$
|u_r(e^{i\theta})|^p\le\int_{-\pi}^{\pi}|f(t)|^pP_r(\theta-t)\,\frac{dt}{2\pi}.
$$

Integrating in \(\theta\) and using Fubini's theorem with \(\int P_r(\theta-t)\,d\theta/2\pi=1\),

$$
\int_{-\pi}^{\pi}|u_r(e^{i\theta})|^pd\theta\le\int_{-\pi}^{\pi}|f(t)|^pdt .
$$

So \(\|u_r\|_p\le\|f\|_p\) for \(1\le p<\infty\). If \(p=\infty\), then \(|u_r(e^{i\theta})|\le\|f\|_\infty\). 
:::

:::note Recall
- Def 2.9 (p. 38): \(C(X)=\{f:X\to\mathbb C\ \text{continuous}\}\), the support of \(f\) is \(\overline{\{x:f(x)\ne0\}}\), and \(C_c(X)\) consists of \(f\in C(X)\) with compact support.
- Thm 3.14: for \(1\le p<\infty\), \(\overline{C_c(X)}=L^p(\mu)\).
- Note 4.24: \(C(\mathbb T)\) is dense in \(L^p(\mathbb T)\) for \(1\le p<\infty\).
:::

:::proof (2)
Choose \(g_k\in C(\mathbb T)\) with \(\|g_k-f\|_p\to0\) and let \(v_k=P[g_k]\). Then

$$
\|u_r-f\|_p\le\|u_r-(v_k)_r\|_p+\|(v_k)_r-g_k\|_p+\|g_k-f\|_p\le2\|f-g_k\|_p+\|(v_k)_r-g_k\|_p
$$

by (1) applied to \(f-g_k\), since \(u_r-(v_k)_r=(P[f-g_k])_r\). Since \(g_k\) is continuous, \((v_k)_r\to g_k\) uniformly as \(r\to1\) (Theorem 11.8), so \(\|(v_k)_r-g_k\|_p\to0\). Hence \(\limsup_{r\to1}\|u_r-f\|_p\le2\|f-g_k\|_p\), and letting \(k\to\infty\) gives the result.
:::

:::fix 교정
노트는 \(\|g_k-f\|_p\to\infty\)로 적었는데 \(\to0\)이다. 또 \(\|(v_k)_r-g_k\|_p\to0\)을 \(g_k(re^{it})\)와 Fubini로 계산한 식은 성립하지 않는다. 11.8의 uniform convergence를 쓰면 된다.
:::

:::proof (3), (4)
(3) Let \(F=f\) on \(\mathbb T\) and \(F=P[f]\) on \(\mathbb D\). By Theorem 11.8, \(F\in C(\bar{\mathbb D})\), so \(F\) is uniformly continuous and \(\|u_r-f\|_\infty\to0\) (and \(\|u_r-f\|_p\le\|u_r-f\|_\infty\)).

(4) By (2) with \(p=1\): \(P[f]=0\Rightarrow u_r=0\Rightarrow\|f\|_1=0\Rightarrow f=0\) a.e. on \(\mathbb T\). ∎
:::
