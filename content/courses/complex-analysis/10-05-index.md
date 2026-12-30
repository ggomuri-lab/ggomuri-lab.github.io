---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.5 The Index (Winding Number)
---
For \(f\) continuous on the boundary of the triangle \(\Delta\), if \(\{a,b,c\}\) is replaced by \(\{a,c,b\}\), then \(\int_{\partial\Delta}f\) changes sign.

:::thm Theorem 10.10 (index)
Let \(\gamma\) be a closed path (i.e. \(\gamma(\alpha)=\gamma(\beta)\)), let \(\Omega=\mathbb C\setminus\gamma^*\), and define

$$
\operatorname{Ind}_\gamma(z)=\frac{1}{2\pi i}\int_\gamma\frac{d\zeta}{\zeta-z}\qquad(z\in\Omega).
$$

\(\operatorname{Ind}_\gamma(z)\) is the **index of \(z\) with respect to \(\gamma\)**. Then

(i) \(\operatorname{Ind}_\gamma:\Omega\to\mathbb Z\) is integer-valued,

(ii) \(\operatorname{Ind}_\gamma\) is constant on each component of \(\Omega\),

(iii) \(\operatorname{Ind}_\gamma=0\) on the unbounded component of \(\Omega\).
:::

:::proof (i) integer-valued
It is sufficient to show \(\exp\Big[\int_\gamma\frac{d\zeta}{\zeta-z}\Big]=1\) for all \(z\in\Omega\), i.e. \(\int_\gamma\frac{d\zeta}{\zeta-z}=2n\pi i\) with \(n\in\mathbb Z\).

The integral does not depend on the parametrization, so assume \(\gamma:[0,1]\to\mathbb C\). Then

$$
\exp\Big[\int_\gamma\frac{d\zeta}{\zeta-z}\Big]=\exp\Big[\int_0^1\frac{\gamma'(s)}{\gamma(s)-z}\,ds\Big].
$$

Consider

$$
\varphi(t)=\exp\Big[\int_0^t\frac{\gamma'(s)}{\gamma(s)-z}\,ds\Big].
$$

Then \(\dfrac{\varphi'(t)}{\varphi(t)}=\dfrac{\gamma'(t)}{\gamma(t)-z}\) whenever \(\gamma'(t)\) exists (all but finitely many points, since \(\gamma\) is piecewise \(C^1\)). Since \(\varphi'(t)=\dfrac{\gamma'(t)}{\gamma(t)-z}\varphi(t)\),

$$
\Big[\frac{\varphi(t)}{\gamma(t)-z}\Big]'=\frac{\varphi'(t)(\gamma(t)-z)-\varphi(t)\gamma'(t)}{(\gamma(t)-z)^2}=0 .
$$

So \(\varphi/(\gamma-z)\) is piecewise constant on \([0,1]\), hence constant on \([0,1]\) because it is continuous (\(\gamma-z\ne0\)). Using \(e^0=1\),

$$
\frac{\varphi(t)}{\gamma(t)-z}=\frac{\varphi(0)}{\gamma(0)-z}=\frac{1}{\gamma(0)-z}
\quad\Longrightarrow\quad
\varphi(t)=\frac{\gamma(t)-z}{\gamma(0)-z}\qquad(t\in[0,1]).
$$

Since \(\gamma\) is closed, \(\varphi(1)=1\), that is, \(\exp\Big[\int_0^1\frac{\gamma'(s)}{\gamma(s)-z}ds\Big]=1\). ∎
:::

:::fix 교정
노트에는 \(n\in\mathbb N\), \(\varphi'/\varphi=\gamma'/(\gamma-s)\), "\(\varphi(t)=1\) for all \(t\)"로 적혀 있다. \(n\)은 정수(\(\mathbb Z\))이고 denominator는 \(\gamma-z\)이며, 1이 되는 것은 \(t=1\)에서의 \(\varphi(1)\)이다.
:::

:::proof (ii), (iii)
(ii) \(\operatorname{Ind}_\gamma\) is continuous and integer-valued on \(\Omega\), and the image of a connected set under a continuous function is connected. So it is constant on each component of \(\Omega\).

(iii)

$$
|\operatorname{Ind}_\gamma(z)|\le\frac{1}{2\pi}\int_\gamma\frac{|d\zeta|}{|\zeta-z|}\qquad(|d\zeta|=|\gamma'(t)|\,dt)
$$

$$
\le\frac{1}{2\pi}\cdot\frac{1}{\operatorname{dist}(\gamma^*,z)}\cdot\ell(\gamma)\;\longrightarrow\;0\quad\text{as }|z|\to\infty,
$$

for \(z\) in the unbounded component. 여기서 dist는 최단 distance이고, \(\ell(\gamma)\)는 눈에 보이는 length가 아니라 반복해서 지나간 length까지 센 것이다. Hence \(\operatorname{Ind}_\gamma(z)=0\) on the unbounded component. ∎
:::

:::note Remark: winding number
\(\operatorname{Ind}_\gamma(z)\) is the **winding number** of \(\gamma\) with respect to \(z\).

Let \(\gamma(t)=a+re^{it}\), \(t\in[0,2n\pi]\). If \(z\in D(a;r)\),

$$
\operatorname{Ind}_\gamma(z)=\frac{1}{2\pi i}\int_\gamma\frac{d\zeta}{\zeta-z}=\frac{ri}{2\pi i}\int_0^{2n\pi}\frac{e^{it}}{(a-z)+re^{it}}\,dt .
$$

At \(z=a\) this gives \(\operatorname{Ind}_\gamma(a)=\frac{r}{2\pi}\int_0^{2n\pi}\frac1r\,dt=n\), so \(\operatorname{Ind}_\gamma(z)=n\) for all \(z\in D(a;r)\); outside it is \(0\) by 10.10 (ii), (iii):

$$
\operatorname{Ind}_\gamma(z)=\begin{cases}n, & |z-a|<r,\\ 0, & |z-a|>r.\end{cases}
$$

If \(-2n\pi\le t\le0\) (opposite direction),

$$
\operatorname{Ind}_\gamma(z)=\begin{cases}-n, & |z-a|<r,\\ 0, & |z-a|>r.\end{cases}
$$
:::

:::fix 교정
노트는 두 번째 경우를 \(|z-a|\ge r\)로 적었지만, \(|z-a|=r\)인 점은 path 위에 있어 winding number가 정의되지 않는다.
:::
