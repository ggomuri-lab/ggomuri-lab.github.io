:::thm 10.15 Cauchy integral formula (CIF) for a convex set
\(\Omega\)를 convex (open), \(f\in H(\Omega)\), \(\gamma\)를 \(\Omega\) 안의 closed path라 하자. \(z\in\Omega\setminus\gamma^*\)이면

$$
f(z)\cdot\operatorname{Ind}_\gamma(z)=\frac{1}{2\pi i}\int_\gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta .
$$

가장 관심 있는 경우는 물론 \(\operatorname{Ind}_\gamma(z)=1\)일 때이다.
:::

:::proof
\(z\in\Omega\setminus\gamma^*\)를 고정하고 다음을 생각하자.

$$
g(w)=\begin{cases}\dfrac{f(w)-f(z)}{w-z}, & w\in\Omega,\ w\ne z,\\[4pt] f'(z), & w=z.\end{cases}
$$

그러면 \(g\in C(\Omega)\cap H(\Omega\setminus\{z\})\)이다. convex set의 Cauchy's theorem에 의해 \(\int_\gamma g(w)\,dw=0\), 즉

$$
\int_\gamma\frac{f(w)-f(z)}{w-z}\,dw=0
\iff
\frac{1}{2\pi i}\int_\gamma\frac{f(w)}{w-z}\,dw=\frac{1}{2\pi i}\int_\gamma\frac{f(z)}{w-z}\,dw
=f(z)\cdot\frac{1}{2\pi i}\int_\gamma\frac{dw}{w-z}=f(z)\operatorname{Ind}_\gamma(z).\quad∎
$$
:::

:::note Remark: derivatives

$$
f'(z)\operatorname{Ind}_\gamma(z)=\frac{1}{2\pi i}\int_\gamma\frac{f(\zeta)}{(\zeta-z)^2}\,d\zeta
$$

(\(\operatorname{Ind}_\gamma\)는 각 component에서 constant이므로 \(z\) 근처에서 constant으로 다룰 수 있다). 일반적으로

$$
f^{(n)}(z)\cdot\operatorname{Ind}_\gamma(z)=\frac{n!}{2\pi i}\int_\gamma\frac{f(\zeta)}{(\zeta-z)^{n+1}}\,d\zeta .
$$
:::

:::fix 교정
노트의 일반 formula에는 \(n!\)이 빠져 있다. integral을 \(z\)에 대해 \(n\)번 differentiate하면 \(n!\)이 나온다.
:::
