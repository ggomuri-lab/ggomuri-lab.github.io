:::def Definition 14.1 (preservation of angles)
점 \(z\ne0\)은 원점에서의 **direction** \(A[z]=\dfrac{z}{|z|}\in\mathbb T\)를 정한다.

\(f: \Omega\to\mathbb C\) (\(\Omega\)는 region), \(z_0\in\Omega\), \(D'(z_0;r)\subset\Omega\)이고 거기서 \(f(z)\ne f(z_0)\)라 하자. 다음 limit가 존재하고 \(\theta\)에 무관하면 \(f\)는 \(z_0\)에서 **preserves angles**라 한다.

$$
\lim_{r\to0}e^{-i\theta}A\big[f(z_0+re^{i\theta})-f(z_0)\big]\qquad(r>0)
$$
:::

:::note
region의 모든 점에서 angle을 보존하는 성질은 derivative가 \(\Omega\)에서 \(0\)이 아닌 holomorphic function의 특징이다. 이것이 derivative가 사라지지 않는 holomorphic function을 **conformal mapping**이라 부르는 이유다.
:::

:::def Definition 14.3 (linear fractional transformation)
\(ad-bc\ne0\)인 \(a,b,c,d\in\mathbb C\)에 대해

$$
z\mapsto\frac{az+b}{cz+d}
$$

를 **linear fractional transformation**이라 한다.
:::

이는 \(S^2\to S^2\)의 map이며 **bijective**이다.

:::fix 교정
노트에는 "\(\infty\mapsto\infty\)"라고 적혀 있다. \(c\ne0\)이면 \(\infty\mapsto a/c\), \(-d/c\mapsto\infty\)이다. \(c=0\)일 때만 \(\infty\mapsto\infty\)이다.
:::

:::thm
모든 linear fractional transformation은 다음 유형들의 composition이다.

(a) translations \(z\mapsto z+b\),

(b) rotations \(z\mapsto az\), \(|a|=1\),

(c) homotheties \(z\mapsto rz\), \(r>0\),

(d) inversion \(z\mapsto1/z\).
:::
