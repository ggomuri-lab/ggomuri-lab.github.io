:::thm Theorem 10.14 (Cauchy's theorem in a convex set)
\(\Omega\)가 convex open set, \(p\in\Omega\), \(f\in H(\Omega\setminus\{p\})\cap C(\Omega)\)라 하자. 그러면 \(\Omega\)에서 \(F'=f\)인 \(F\in H(\Omega)\)가 있다. 따라서 \(\Omega\) 안의 모든 closed path \(\gamma\)에 대해 \(\int_\gamma f\,dz=0\)이다.
:::

:::proof
\(a\in\Omega\)를 고정하고 다음을 정의한다.

$$
F(z)=\int_{[a,z]}f(\zeta)\,d\zeta,
$$

여기서 \([a,z]\)는 \(a\)에서 \(z\)까지의 segment다. \(z,z_0\in\Omega\)라 하자. Theorem 10.13에 의해 vertex가 \(a,z_0,z\)인 triangle에서 \(\int_{\partial\Delta}f\,d\zeta=0\)이다. 따라서 \(z_0\)를 고정하면

$$
F(z)-F(z_0)=\int_{[z_0,z]}f\,d\zeta .
$$

그러므로

$$
\frac{F(z)-F(z_0)}{z-z_0}-f(z_0)=\frac{1}{z-z_0}\int_{[z_0,z]}\big(f(\zeta)-f(z_0)\big)\,d\zeta,
$$

그리고

$$
\left|\frac{F(z)-F(z_0)}{z-z_0}-f(z_0)\right|\le\frac{1}{|z-z_0|}\,\|f-f(z_0)\|_{[z_0,z]}\,|z-z_0|
=\|f-f(z_0)\|_{[z_0,z]}\;\longrightarrow\;0
$$

가 \(f\)의 continuity에 의해 \(z\to z_0\)일 때 성립한다. 따라서 \(\Omega\)에서 \(F'=f\)이다. ∎
:::
