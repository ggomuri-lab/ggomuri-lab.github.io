:::thm Theorem 10.12
\(F\in H(\Omega)\)이고 \(F'\)가 \(\Omega\)에서 continuous라 하자. 그러면 \(\Omega\) 안의 모든 closed path \(\gamma\)에 대해 \(\int_\gamma F'\,dz=0\)이다.
:::

:::proof
\(\gamma:[\alpha,\beta]\to\mathbb C\)라 하자. 그러면

$$
\int_\gamma F'\,dz=\int_\alpha^\beta F'(\gamma(t))\,\gamma'(t)\,dt=\int_\alpha^\beta(F\circ\gamma)'(t)\,dt
\overset{\text{FTC}}{=}F(\gamma(\beta))-F(\gamma(\alpha))=0,
$$

path가 closed이기 때문이다. ∎
:::

:::thm Corollary
모든 \(n\in\mathbb Z\setminus\{-1\}\)에 대해 \(z^n\)은 \(z^{n+1}/(n+1)\)의 derivative이므로

$$
\int_\gamma z^n\,dz=0
$$

가 모든 closed path \(\gamma\)에서 성립한다 (\(n=-2,-3,\dots\)이면 \(0\notin\gamma^*\)). 그러나 \(n=-1\)이면 (\(0\notin\gamma^*\)일 때)

$$
\int_\gamma\frac1z\,dz=2\pi i\,\operatorname{Ind}_\gamma(0).
$$
:::

:::fix 교정
노트의 마지막 식은 \(2\pi i\operatorname{Ind}_\gamma(-z)\), \((0\in\gamma^*)\)로 적혀 있다. \(1/z\)의 integral은 원점의 winding number이며, 원점이 path 위에 있으면 안 된다.
:::

:::thm Theorem 10.13 (Cauchy's theorem for a triangle)
\(\Delta\)를 \(\Omega\) 안의 closed triangle (side까지 포함), \(p\in\Omega\), \(f\in H(\Omega\setminus\{p\})\cap C(\Omega)\)라 하자. 그러면

$$
\int_{\partial\Delta}f(z)\,dz=0 .
$$
:::

:::proof Step 1. \(p\notin\Delta\)
side의 중점을 이어 \(\Delta\)를 4개의 작은 triangle \(\Delta^1,\dots,\Delta^4\)로 나눈다. 안쪽 side의 integral은 서로 지워지므로

$$
\int_{\partial\Delta}f\,dz=\sum_{j=1}^4\int_{\partial\Delta^j}f\,dz
\;\Longrightarrow\;
\Big|\int_{\partial\Delta}f\,dz\Big|\le\sum_{j=1}^4\Big|\int_{\partial\Delta^j}f\,dz\Big| .
$$

따라서 \(\big|\int_{\partial\Delta^{j_0}}f\big|\ge\frac14\big|\int_{\partial\Delta}f\big|\)인 \(j_0\)가 있다. \(\Delta_1=\Delta^{j_0}\)라 두고 같은 논법을 반복한다 (4개로 쪼개고 absolute value가 가장 큰 것을 고른다). 그러면 다음을 만족하는 \(\Delta\supset\Delta_1\supset\Delta_2\supset\cdots\)를 얻는다.

$$
\ell(\partial\Delta_n)=\frac{1}{2^n}\,\ell(\partial\Delta),\qquad
\Big|\int_{\partial\Delta_n}f\,dz\Big|\ge\frac{1}{4^n}\Big|\int_{\partial\Delta}f\,dz\Big|\qquad(n=1,2,3,\dots).
$$

\(\Delta\)는 compact (closed, bounded)이므로 finite intersection property에 의해 \(\bigcap_{n}\Delta_n\ne\emptyset\)이고, \(\bigcap_{n=1}^\infty\Delta_n=\{z_0\}\)인 \(z_0\in\Delta\)가 유일하게 있다. 다음을 정의한다.

$$
g(z)=\begin{cases}\dfrac{f(z)-f(z_0)}{z-z_0}-f'(z_0), & z\ne z_0,\\[4pt] 0, & z=z_0.\end{cases}
$$

(\(f'(z_0)\)가 존재하므로 \(g\)는 \(z_0\)에서 continuous이다.) 그러면 \(f(z)=f(z_0)+f'(z_0)(z-z_0)+g(z)(z-z_0)\)이다. 앞의 두 항은 polynomial이므로 corollary에 의해 closed path 위의 integral이 \(0\)이고

$$
\int_{\partial\Delta_n}f\,dz=\int_{\partial\Delta_n}g(z)(z-z_0)\,dz .
$$

그러므로

$$
\begin{aligned}
\Big|\int_{\partial\Delta}f\,dz\Big|&\le4^n\Big|\int_{\partial\Delta_n}f\,dz\Big|=4^n\Big|\int_{\partial\Delta_n}g(z)(z-z_0)\,dz\Big|\\
&\le4^n\,\|g\|_{\partial\Delta_n}\sup_{z\in\partial\Delta_n}|z-z_0|\;\ell(\partial\Delta_n)\\
&\le4^n\,\|g\|_{\partial\Delta_n}\,\ell(\partial\Delta_n)^2=\|g\|_{\partial\Delta_n}\,\ell(\partial\Delta)^2\\
&=\|g-g(z_0)\|_{\partial\Delta_n}\,\ell(\partial\Delta)^2\;\longrightarrow\;0\quad\text{as }n\to\infty
\end{aligned}
$$

(\(\because g\)는 \(\Delta\)에서 continuous). 따라서 \(\int_{\partial\Delta}f\,dz=0\)이다.
:::

:::fix 교정
노트는 분해식에서 constant term \(f(z_0)\)를 생략하고 \(\partial\Delta\)와 \(\partial\Delta_n\)을 섞어 적었다. 위와 같이 \(\partial\Delta_n\) 위에서 polynomial 부분을 없앤다.
:::

:::proof Step 2. \(p\)가 \(\Delta\)의 vertex
vertex \(p\)에서 작은 triangle \(\Delta_\varepsilon\)를 잘라내고 나머지를 \(p\)를 포함하지 않는 triangle들로 나눈다. Step 1에 의해 그 integral들은 \(0\)이므로

$$
\int_{\partial\Delta}f\,dz=\int_{\partial\Delta_\varepsilon}f\,dz\;\longrightarrow\;0\quad\text{as }\varepsilon\to0
$$

(triangle을 계속 줄이면 한 점 위의 integral이 되어 \(0\)).
:::

:::proof Step 3. \(p\)가 \(\Delta\)의 interior point
\(p\)와 세 vertex를 잇는다. 세 triangle 모두 \(p\)를 vertex로 가지므로 Step 2에 의해 \(\int_{\partial\Delta}f\,dz=0\)이다. ∎
:::

:::note 보충
\(p\)가 변 위(vertex가 아닌 점)에 있는 경우는 노트에 없다. \(p\)와 마주 보는 vertex를 이어 두 triangle로 나누면 Step 2로 끝난다.
:::
