:::thm Theorem 11.16
\(1\le p\le\infty\), \(f\in L^p(\mathbb T)\), \(u=P[f]\), \(0\le r<1\)에서 \(u_r(z)=u(rz)\)라 하자.

(1) \(1\le p\le\infty\): \(\|u_r\|_p\le\|f\|_p\).

(2) \(1\le p<\infty\): \(r\to1\)일 때 \(\|u_r-f\|_p\to0\).

(3) \(f\in C(\mathbb T)\): \(r\to1\)일 때 \(\|u_r-f\|_\infty\to0\).

(4) \(P[f]=0\Rightarrow f=0\) (즉 Poisson integral은 a.e. 의미에서 one-to-one).
:::

:::proof (1)
Poisson integral formula에 의해

$$
u_r(e^{i\theta})=\int_{-\pi}^{\pi}P_r(\theta-t)f(t)\,\frac{dt}{2\pi}=\int f\,d\mu,\qquad d\mu(t)=P_r(\theta-t)\,\frac{dt}{2\pi}
$$

(\(\mu\)는 probability measure). \(x\mapsto|x|^p\)가 convex이므로 Jensen's inequality에 의해

$$
|u_r(e^{i\theta})|^p\le\int_{-\pi}^{\pi}|f(t)|^pP_r(\theta-t)\,\frac{dt}{2\pi}.
$$

\(\theta\)에 대해 integrate하고 \(\int P_r(\theta-t)\,d\theta/2\pi=1\)과 함께 Fubini's theorem을 쓰면

$$
\int_{-\pi}^{\pi}|u_r(e^{i\theta})|^pd\theta\le\int_{-\pi}^{\pi}|f(t)|^pdt .
$$

따라서 \(1\le p<\infty\)에서 \(\|u_r\|_p\le\|f\|_p\)이다. \(p=\infty\)이면 \(|u_r(e^{i\theta})|\le\|f\|_\infty\)이다. 
:::

:::note Recall
- Def 2.9 (p. 38): \(C(X)=\{f:X\to\mathbb C\ \text{continuous}\}\), \(f\)의 support는 \(\overline{\{x:f(x)\ne0\}}\), \(C_c(X)\)는 compact support를 갖는 \(f\in C(X)\)의 모임.
- Thm 3.14: \(1\le p<\infty\)에서 \(\overline{C_c(X)}=L^p(\mu)\).
- Note 4.24: \(1\le p<\infty\)에서 \(C(\mathbb T)\)는 \(L^p(\mathbb T)\)에서 dense.
:::

:::proof (2)
\(\|g_k-f\|_p\to0\)인 \(g_k\in C(\mathbb T)\)를 택하고 \(v_k=P[g_k]\)라 하자. 그러면

$$
\|u_r-f\|_p\le\|u_r-(v_k)_r\|_p+\|(v_k)_r-g_k\|_p+\|g_k-f\|_p\le2\|f-g_k\|_p+\|(v_k)_r-g_k\|_p
$$

이는 \(u_r-(v_k)_r=(P[f-g_k])_r\)이므로 \(f-g_k\)에 (1)을 적용한 것이다. \(g_k\)가 continuous이므로 \(r\to1\)일 때 \((v_k)_r\to g_k\) uniformly (Theorem 11.8), 따라서 \(\|(v_k)_r-g_k\|_p\to0\)이다. 그러므로 \(\limsup_{r\to1}\|u_r-f\|_p\le2\|f-g_k\|_p\)이고 \(k\to\infty\)로 보내면 된다.
:::

:::fix 교정
노트는 \(\|g_k-f\|_p\to\infty\)로 적었는데 \(\to0\)이다. 또 \(\|(v_k)_r-g_k\|_p\to0\)을 \(g_k(re^{it})\)와 Fubini로 계산한 식은 성립하지 않는다. 11.8의 uniform convergence를 쓰면 된다.
:::

:::proof (3), (4)
(3) \(\mathbb T\)에서 \(F=f\), \(\mathbb D\)에서 \(F=P[f]\)라 하자. Theorem 11.8에 의해 \(F\in C(\bar{\mathbb D})\)이므로 \(F\)는 uniformly continuous이고 \(\|u_r-f\|_\infty\to0\)이다 (또한 \(\|u_r-f\|_p\le\|u_r-f\|_\infty\)).

(4) \(p=1\)인 (2)에 의해: \(P[f]=0\Rightarrow u_r=0\Rightarrow\|f\|_1=0\Rightarrow\mathbb T\)에서 \(f=0\) a.e. ∎
:::
