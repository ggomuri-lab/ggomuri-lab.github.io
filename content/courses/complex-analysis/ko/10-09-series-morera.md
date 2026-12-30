:::thm Theorem 10.16
모든 holomorphic function은 locally power series로 표현된다.
:::

:::proof
\(f\in H(\Omega)\), \(a\in\Omega\)라 하고 \(\bar D(a;r)\subset\Omega\)인 \(r\)를 택한다. \(\gamma(t)=a+re^{it}\ (0\le t\le2\pi)\), \(z\in D(a;r)\)라 하자. 그러면

$$
\operatorname{Ind}_\gamma(a)=\frac{1}{2\pi i}\int_0^{2\pi}\frac{rie^{i\theta}}{re^{i\theta}}\,d\theta=1
\;\Longrightarrow\;\operatorname{Ind}_\gamma(z)=1\quad\forall z\in D(a;r)\quad(\text{by Thm 10.10}).
$$

CIF (center \(a\), radius \(r\)인 circle을 counterclockwise로 도는 integral)에 의해

$$
f(z)=\frac{1}{2\pi i}\oint_{|\zeta-a|=r}\frac{f(\zeta)}{\zeta-z}\,d\zeta
=\frac{1}{2\pi i}\int_0^{2\pi}\frac{f(a+re^{it})}{(a+re^{it})-z}\,ire^{it}\,dt
=\int_0^{2\pi}\frac{d\mu(t)}{\gamma(t)-z},
$$

여기서 \(d\mu(t)=\frac{r}{2\pi}f(a+re^{it})e^{it}\,dt\)는 complex measure이다. 따라서 Theorem 10.7에 의해 \(f\)는 \(D(a;r)\)에서 power series로 표현된다. ∎
:::

:::fix 교정
노트의 손글씨 주석은 "clockwise"으로 읽히는데, \(t\)가 증가할 때 \(a+re^{it}\)는 counterclockwise로 돈다.
:::

:::thm Corollary
\(f\in H(\Omega)\)이면 \(f'\in H(\Omega)\)이다.
:::

:::proof
Theorem 10.6: \(f\)가 \(\Omega\)에서 power series로 표현되면 \(f\in H(\Omega)\)이고 \(f'\)도 \(\Omega\)에서 power series로 표현된다. Theorem 10.16: 모든 \(f\in H(\Omega)\)는 \(\Omega\)에서 power series로 표현된다. 따라서 \(f'\in H(\Omega)\)이다. ∎
:::

:::note Remark
power series로 표현 가능 \(\iff\) holomorphic.
:::

Cauchy theorem에는 유용한 converse가 있다.

:::thm 10.17 Morera's theorem
\(f\in C(\Omega)\)이고 모든 closed triangle \(\Delta\subset\Omega\)에서 \(\int_{\partial\Delta}f\,dz=0\)이라 하자. 그러면 \(f\in H(\Omega)\)이다.
:::

:::proof
\(V\subset\Omega\)를 convex open set, \(a\in V\)라 하고 다음을 정의한다.

$$
F(z)=\int_{[a,z]}f(\zeta)\,d\zeta,\qquad z\in V.
$$

(가정에 의해) 모든 \(\Delta\subset V\)에서 \(\int_{\partial\Delta}f\,dz=0\)이므로 Theorem 10.14의 논법에 의해 \(V\)에서 \(F'=f\)이다. 따라서 \(F\in H(V)\)이고 위의 corollary에 의해 \(f=F'\in H(V)\)이다. \(V\)는 임의였으므로 \(f\in H(\Omega)\)이다. ∎
:::

:::fix 교정·보충
노트는 \(F'=f\)에서 증명을 끝낸다. \(f\)가 holomorphic이라는 결론에는 "holomorphic function의 derivative는 holomorphic"(위의 corollary)이 한 번 더 필요하다. 노트의 질문 "open set에는 항상 convex set이 있는가?"의 답: open set의 각 점은 그 안에 들어가는 disc(convex set)을 가진다.
:::

:::note Remark
\(f\in C(\Omega)\)일 때: power series로 표현 \(\iff\) holomorphic \(\iff\) 모든 triangle에서 \(\int_{\partial\Delta}f\,dz=0\).
:::

:::ex Example of Morera's theorem
다음을 정의한다.

$$
G(z)=\int_{-\infty}^{\infty}\varphi(t)\left[\frac{\sin(z-t)}{z-t}\right]^2dt,\qquad\varphi\in L^1(\mathbb R).
$$

그러면 \(G\)는 entire이다.

아이디어:

(i) \(G\)는 well defined, 즉 \(\varphi(t)\left|\frac{\sin(z-t)}{z-t}\right|^2\in L^1(\mathbb R)\)이다.

(ii) \(G\)는 continuous이다 (dominating function을 찾은 뒤 LDCT).

(iii) Morera's theorem과 Fubini's theorem을 적용하면 \(G\in H(\mathbb C)\)이다.
:::
