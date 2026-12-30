triangle \(\Delta\)의 boundary에서 continuous인 \(f\)에 대해 \(\{a,b,c\}\)를 \(\{a,c,b\}\)로 바꾸면 \(\int_{\partial\Delta}f\)의 sign이 바뀐다.

:::thm Theorem 10.10 (index)
\(\gamma\)를 closed path (즉 \(\gamma(\alpha)=\gamma(\beta)\)), \(\Omega=\mathbb C\setminus\gamma^*\)라 하고 다음과 같이 정의한다.

$$
\operatorname{Ind}_\gamma(z)=\frac{1}{2\pi i}\int_\gamma\frac{d\zeta}{\zeta-z}\qquad(z\in\Omega).
$$

\(\operatorname{Ind}_\gamma(z)\)를 **\(\gamma\)에 대한 \(z\)의 index**라 한다. 그러면

(i) \(\operatorname{Ind}_\gamma:\Omega\to\mathbb Z\)는 integer-valued이다.

(ii) \(\operatorname{Ind}_\gamma\)는 \(\Omega\)의 각 component에서 constant이다.

(iii) \(\Omega\)의 unbounded component에서 \(\operatorname{Ind}_\gamma=0\)이다.
:::

:::proof (i) integer-valued
모든 \(z\in\Omega\)에서 \(\exp\Big[\int_\gamma\frac{d\zeta}{\zeta-z}\Big]=1\), 즉 \(\int_\gamma\frac{d\zeta}{\zeta-z}=2n\pi i\ (n\in\mathbb Z)\)임을 보이면 충분하다.

integral은 parametrization에 무관하므로 \(\gamma:[0,1]\to\mathbb C\)라 가정한다. 그러면

$$
\exp\Big[\int_\gamma\frac{d\zeta}{\zeta-z}\Big]=\exp\Big[\int_0^1\frac{\gamma'(s)}{\gamma(s)-z}\,ds\Big].
$$

다음을 생각하자.

$$
\varphi(t)=\exp\Big[\int_0^t\frac{\gamma'(s)}{\gamma(s)-z}\,ds\Big].
$$

\(\gamma'(t)\)가 존재하는 곳에서 (\(\gamma\)가 piecewise \(C^1\)이므로 유한 개의 점을 빼고 모두) \(\dfrac{\varphi'(t)}{\varphi(t)}=\dfrac{\gamma'(t)}{\gamma(t)-z}\)이다. \(\varphi'(t)=\dfrac{\gamma'(t)}{\gamma(t)-z}\varphi(t)\)이므로

$$
\Big[\frac{\varphi(t)}{\gamma(t)-z}\Big]'=\frac{\varphi'(t)(\gamma(t)-z)-\varphi(t)\gamma'(t)}{(\gamma(t)-z)^2}=0 .
$$

따라서 \(\varphi/(\gamma-z)\)는 \([0,1]\)에서 piecewise constant이고, continuous (\(\gamma-z\ne0\))이므로 \([0,1]\)에서 constant이다. \(e^0=1\)을 쓰면

$$
\frac{\varphi(t)}{\gamma(t)-z}=\frac{\varphi(0)}{\gamma(0)-z}=\frac{1}{\gamma(0)-z}
\quad\Longrightarrow\quad
\varphi(t)=\frac{\gamma(t)-z}{\gamma(0)-z}\qquad(t\in[0,1]).
$$

\(\gamma\)가 closed이므로 \(\varphi(1)=1\), 즉 \(\exp\Big[\int_0^1\frac{\gamma'(s)}{\gamma(s)-z}ds\Big]=1\)이다. ∎
:::

:::fix 교정
노트에는 \(n\in\mathbb N\), \(\varphi'/\varphi=\gamma'/(\gamma-s)\), "\(\varphi(t)=1\) for all \(t\)"로 적혀 있다. \(n\)은 정수(\(\mathbb Z\))이고 denominator는 \(\gamma-z\)이며, 1이 되는 것은 \(t=1\)에서의 \(\varphi(1)\)이다.
:::

:::proof (ii), (iii)
(ii) \(\operatorname{Ind}_\gamma\)는 \(\Omega\)에서 continuous이고 integer-valued이며, connected set의 continuous image는 connected이다. 따라서 \(\Omega\)의 각 component에서 constant이다.

(iii)

$$
|\operatorname{Ind}_\gamma(z)|\le\frac{1}{2\pi}\int_\gamma\frac{|d\zeta|}{|\zeta-z|}\qquad(|d\zeta|=|\gamma'(t)|\,dt)
$$

$$
\le\frac{1}{2\pi}\cdot\frac{1}{\operatorname{dist}(\gamma^*,z)}\cdot\ell(\gamma)\;\longrightarrow\;0\quad\text{as }|z|\to\infty,
$$

여기서 \(z\)는 unbounded component의 점이다. dist는 최단 distance이고, \(\ell(\gamma)\)는 눈에 보이는 length가 아니라 반복해서 지나간 length까지 센 것이다. 따라서 unbounded component에서 \(\operatorname{Ind}_\gamma(z)=0\)이다. ∎
:::

:::note Remark: winding number
\(\operatorname{Ind}_\gamma(z)\)는 \(z\)에 대한 \(\gamma\)의 **winding number**이다.

\(\gamma(t)=a+re^{it}\), \(t\in[0,2n\pi]\)라 하자. \(z\in D(a;r)\)이면

$$
\operatorname{Ind}_\gamma(z)=\frac{1}{2\pi i}\int_\gamma\frac{d\zeta}{\zeta-z}=\frac{ri}{2\pi i}\int_0^{2n\pi}\frac{e^{it}}{(a-z)+re^{it}}\,dt .
$$

\(z=a\)에서 \(\operatorname{Ind}_\gamma(a)=\frac{r}{2\pi}\int_0^{2n\pi}\frac1r\,dt=n\)이므로 모든 \(z\in D(a;r)\)에서 \(\operatorname{Ind}_\gamma(z)=n\)이다. 바깥에서는 10.10 (ii), (iii)에 의해 \(0\)이다.

$$
\operatorname{Ind}_\gamma(z)=\begin{cases}n, & |z-a|<r,\\ 0, & |z-a|>r.\end{cases}
$$

\(-2n\pi\le t\le0\) (반대 방향)이면

$$
\operatorname{Ind}_\gamma(z)=\begin{cases}-n, & |z-a|<r,\\ 0, & |z-a|>r.\end{cases}
$$
:::

:::fix 교정
노트는 두 번째 경우를 \(|z-a|\ge r\)로 적었지만, \(|z-a|=r\)인 점은 path 위에 있어 winding number가 정의되지 않는다.
:::
