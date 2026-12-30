:::def Recall
\(X\) 안의 closed curve \(\gamma\)가 constant curve와 homotopic이면 **null-homotopic**이라 한다. \(X\)의 모든 closed curve가 null-homotopic이면 \(X\)를 **simply connected**라 한다.
:::

:::thm Theorem 13.11
region \(\Omega\subset\mathbb C\)에 대해 다음은 동치이다.

(a) \(\Omega\)는 \(\mathbb D=D(0;1)\)과 homeomorphic이다.

(b) \(\Omega\)는 simply connected이다.

(c) \(\Omega\) 안의 모든 closed path \(\gamma\)에 대해 \(S^2\setminus\Omega\)에서 \(\operatorname{Ind}_\gamma=0\).

(d) \(S^2\setminus\Omega\)는 connected이다.

(e) 모든 \(f\in H(\Omega)\)는 polynomial의 u.o.c.s. limit이다.

(f) 모든 \(f\in H(\Omega)\)와 \(\Omega\) 안의 모든 closed path \(\gamma\)에 대해 \(\int_\gamma f(z)\,dz=0\).

(g) 모든 \(f\in H(\Omega)\)는 \(F'=f\)인 \(F\in H(\Omega)\)를 갖는다.

(h) 모든 zero free \(f\in H(\Omega)\)는 \(f=e^g\)인 \(g\in H(\Omega)\)를 갖는다.

(j) 모든 zero free \(f\in H(\Omega)\)는 \(f=\varphi^2\)인 \(\varphi\in H(\Omega)\)를 갖는다.
:::

:::note Remark
(h)는 \(f\)가 \(\Omega\)에서 **holomorphic logarithm**을 가진다는 뜻이고, (j)는 **holomorphic square root**를 가진다는 뜻이다.
:::

:::proof (a) ⇒ (b) ⇒ (c)
(a) ⇒ (b): trivial (\(\mathbb D\)는 simply connected).

(b) ⇒ (c): \(\gamma\)는 index가 \(0\)인 constant path와 homotopic이다. Theorem 10.40을 적용한다.
:::

:::proof (c) ⇒ (d)
아니라고 하자: \(S^2\setminus\Omega=K\cup H\), \(K,H\)는 empty set이 아닌 closed set이고 disjoint; WLOG \(\infty\in H\). \(W=\Omega\cup K=S^2\setminus H\)라 하면 \(\mathbb C\)에서 open이고 \(K\subset W\)는 compact (\(\infty\notin K\))이다. Theorem 13.5에 의해 \(W\setminus K=\Omega\) 안의 cycle \(\Gamma\)가 있어

$$
f(z)=\frac{1}{2\pi i}\int_\Gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta\qquad(z\in K,\ f\in H(W)).
$$

\(f=1\)로 두면 \(K\)에서 \(\operatorname{Ind}_\Gamma=1\)이다. 그러나 \(\Gamma\)는 \(\Omega\) 안의 cycle이고 \(K\subset S^2\setminus\Omega\)이므로 (c)에 의해 \(K\)에서 \(\operatorname{Ind}_\Gamma=0\)이다. contradiction.
:::

:::proof (d) ⇒ (e) ⇒ (f)
(d) ⇒ (e): Runge (\(A=\{\infty\}\)인 Theorem 13.9; compact set 위에서는 13.7).

(e) ⇒ (f): \(P_n\to f\) u.o.c.s.인 polynomial을 잡는다. 그러면

$$
\int_\gamma f(z)\,dz=\lim_{n\to\infty}\int_\gamma P_n(z)\,dz=0
$$

Cauchy's theorem에 의해서이다 (따라서 boundary에 상관없이 \(f\)의 integral은 \(0\)).
:::

:::proof (f) ⇒ (g)
\(z_0\in\Omega\)를 고정하고 \(F(z)=\int_{\Gamma(z)}f(\zeta)\,d\zeta\)라 정의한다. \(\Gamma(z)\)는 \(z_0\)에서 \(z\)까지의 \(\Omega\) 안의 임의의 path이다 ((f)에 의해 well-defined). \(a\in\Omega\), \(D(a;r)\subset\Omega\)라 하자. \(z\in D(a;r)\), \(z\ne a\)이면

$$
\frac{F(z)-F(a)}{z-a}=\frac{1}{z-a}\int_{[a,z]}f(\zeta)\,d\zeta\;\to f(a)
$$

가 \(f\)의 continuity에 의해 성립한다. 따라서 \(\Omega\)에서 \(F'=f\)이다.
:::

:::proof (g) ⇒ (h) ⇒ (j) ⇒ (a)
(g) ⇒ (h): \(f\)가 zero free이므로 \(f'/f\in H(\Omega)\)이고 \(F'=f'/f\)인 \(F\)가 있다. 그러면

$$
(e^{-F}f)'=-F'e^{-F}f+e^{-F}f'=0,
$$

이므로 어떤 \(g\)에 대해 \(f=\text{const}\cdot e^F=e^g\) (\(g=\log f\))이다.

(h) ⇒ (j): \(f=e^g=(e^{g/2})^2\); \(\varphi=e^{g/2}\)로 둔다.

(j) ⇒ (a): \(\Omega=\mathbb C\)이면 \(z\mapsto z/(1+|z|)\)가 homeomorphism이고, \(\Omega\ne\mathbb C\)이면 Riemann mapping theorem(14.8, 증명에서 (j)만 쓴다). ∎
:::

:::fix 교정
노트의 (g) ⇒ (h)에는 \(F'=(1/f)'=f'/f\)라고 적혀 있다. 필요한 것은 \(F'=f'/f\)이다. (d) ⇒ (e)는 region \(\Omega\) 전체에 대한 approximation이므로 13.7보다 13.9를 쓰는 것이 정확하다.
:::
