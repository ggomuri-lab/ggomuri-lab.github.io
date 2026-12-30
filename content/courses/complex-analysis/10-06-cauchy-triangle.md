---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.6 Local Cauchy Theorem: Triangles
---
:::thm Theorem 10.12
Suppose \(F\in H(\Omega)\) and \(F'\) is continuous on \(\Omega\). Then \(\int_\gamma F'\,dz=0\) for every closed path \(\gamma\) in \(\Omega\).
:::

:::proof
Let \(\gamma:[\alpha,\beta]\to\mathbb C\). Then

$$
\int_\gamma F'\,dz=\int_\alpha^\beta F'(\gamma(t))\,\gamma'(t)\,dt=\int_\alpha^\beta(F\circ\gamma)'(t)\,dt
\overset{\text{FTC}}{=}F(\gamma(\beta))-F(\gamma(\alpha))=0,
$$

since the path is closed. ∎
:::

:::thm Corollary
Since \(z^n\) is the derivative of \(z^{n+1}/(n+1)\) for every \(n\in\mathbb Z\setminus\{-1\}\),

$$
\int_\gamma z^n\,dz=0
$$

for every closed path \(\gamma\) (with \(0\notin\gamma^*\) if \(n=-2,-3,\dots\)). But for \(n=-1\) (and \(0\notin\gamma^*\)),

$$
\int_\gamma\frac1z\,dz=2\pi i\,\operatorname{Ind}_\gamma(0).
$$
:::

:::fix 교정
노트의 마지막 식은 \(2\pi i\operatorname{Ind}_\gamma(-z)\), \((0\in\gamma^*)\)로 적혀 있다. \(1/z\)의 integral은 원점의 winding number이며, 원점이 path 위에 있으면 안 된다.
:::

:::thm Theorem 10.13 (Cauchy's theorem for a triangle)
Suppose \(\Delta\) is a closed triangle (side까지 포함) in \(\Omega\), \(p\in\Omega\), and \(f\in H(\Omega\setminus\{p\})\cap C(\Omega)\). Then

$$
\int_{\partial\Delta}f(z)\,dz=0 .
$$
:::

:::proof Step 1. \(p\notin\Delta\)
Divide \(\Delta\) into 4 small triangles \(\Delta^1,\dots,\Delta^4\) by joining the midpoints. The integrals along the inner sides cancel, so

$$
\int_{\partial\Delta}f\,dz=\sum_{j=1}^4\int_{\partial\Delta^j}f\,dz
\;\Longrightarrow\;
\Big|\int_{\partial\Delta}f\,dz\Big|\le\sum_{j=1}^4\Big|\int_{\partial\Delta^j}f\,dz\Big| .
$$

Hence there is \(j_0\) with \(\big|\int_{\partial\Delta^{j_0}}f\big|\ge\frac14\big|\int_{\partial\Delta}f\big|\). Let \(\Delta_1=\Delta^{j_0}\) and repeat the argument (4개로 쪼개고 absolute value가 가장 큰 것을 고른다). We get triangles \(\Delta\supset\Delta_1\supset\Delta_2\supset\cdots\) with

$$
\ell(\partial\Delta_n)=\frac{1}{2^n}\,\ell(\partial\Delta),\qquad
\Big|\int_{\partial\Delta_n}f\,dz\Big|\ge\frac{1}{4^n}\Big|\int_{\partial\Delta}f\,dz\Big|\qquad(n=1,2,3,\dots).
$$

Since \(\Delta\) is compact (closed and bounded), by the finite intersection property \(\bigcap_{n}\Delta_n\ne\emptyset\), and there is a unique \(z_0\in\Delta\) with \(\bigcap_{n=1}^\infty\Delta_n=\{z_0\}\). Define

$$
g(z)=\begin{cases}\dfrac{f(z)-f(z_0)}{z-z_0}-f'(z_0), & z\ne z_0,\\[4pt] 0, & z=z_0.\end{cases}
$$

(Note: \(g\) is continuous at \(z_0\) since \(f'(z_0)\) exists.) Then \(f(z)=f(z_0)+f'(z_0)(z-z_0)+g(z)(z-z_0)\). The first two terms form a polynomial, whose integral over a closed path is \(0\) by the corollary, so

$$
\int_{\partial\Delta_n}f\,dz=\int_{\partial\Delta_n}g(z)(z-z_0)\,dz .
$$

Therefore

$$
\begin{aligned}
\Big|\int_{\partial\Delta}f\,dz\Big|&\le4^n\Big|\int_{\partial\Delta_n}f\,dz\Big|=4^n\Big|\int_{\partial\Delta_n}g(z)(z-z_0)\,dz\Big|\\
&\le4^n\,\|g\|_{\partial\Delta_n}\sup_{z\in\partial\Delta_n}|z-z_0|\;\ell(\partial\Delta_n)\\
&\le4^n\,\|g\|_{\partial\Delta_n}\,\ell(\partial\Delta_n)^2=\|g\|_{\partial\Delta_n}\,\ell(\partial\Delta)^2\\
&=\|g-g(z_0)\|_{\partial\Delta_n}\,\ell(\partial\Delta)^2\;\longrightarrow\;0\quad\text{as }n\to\infty
\end{aligned}
$$

(\(\because g\) is continuous on \(\Delta\)). Hence \(\int_{\partial\Delta}f\,dz=0\).
:::

:::fix 교정
노트는 분해식에서 constant term \(f(z_0)\)를 생략하고 \(\partial\Delta\)와 \(\partial\Delta_n\)을 섞어 적었다. 위와 같이 \(\partial\Delta_n\) 위에서 polynomial 부분을 없앤다.
:::

:::proof Step 2. \(p\) is a vertex of \(\Delta\)
Cut off a small triangle \(\Delta_\varepsilon\) at the vertex \(p\) and split the rest into triangles not containing \(p\); their integrals are \(0\) by Step 1. So

$$
\int_{\partial\Delta}f\,dz=\int_{\partial\Delta_\varepsilon}f\,dz\;\longrightarrow\;0\quad\text{as }\varepsilon\to0
$$

(triangle을 계속 줄이면 한 점 위의 integral이 되어 \(0\)).
:::

:::proof Step 3. \(p\) is an interior point of \(\Delta\)
Join \(p\) to the three vertices. Each of the three triangles has \(p\) as a vertex, so by Step 2, \(\int_{\partial\Delta}f\,dz=0\). ∎
:::

:::note 보충
\(p\)가 변 위(vertex가 아닌 점)에 있는 경우는 노트에 없다. \(p\)와 마주 보는 vertex를 이어 두 triangle로 나누면 Step 2로 끝난다.
:::
