:::def 5.2 Normed linear space
complex vector space \(X\)의 각 \(x\in X\)에 음이 아닌 실수 \(\|x\|\) (\(x\)의 **norm**)가 대응되어 다음을 만족하면 \(X\)를 **normed linear space**라 한다.

1. 모든 \(x,y\in X\)에 대해 \(\|x+y\|\le\|x\|+\|y\|\),
2. 모든 \(x\in X\)와 scalar \(a\)에 대해 \(\|ax\|=|a|\,\|x\|\),
3. \(\|x\|=0\)이면 \(x=0\).
:::

왜 norm인가? norm은 metric \(\|x-y\|\)를 주고, metric은 convergence를 준다.

:::def Banach space
norm이 정의하는 metric에 대해 **complete**인, 즉 모든 Cauchy sequence가 norm으로 수렴하는 normed linear space를 **Banach space**라 한다. triangle inequality에 의해

$$
\|x-y\|\le\|x-z\|+\|z-y\|\qquad(x,y,z\in X),
$$

이므로 \(\|x-y\|\)는 실제로 metric이다.
:::

:::note
모든 Hilbert space는 inner product가 주는 norm \(\|x\|=\langle x,x\rangle^{1/2}\)에 대해 Banach space이다.
:::

:::def Bounded linear transformation
\(X,Y\)를 normed linear space, \(\Lambda: X\to Y\)를 linear transformation (operator, map)이라 하자. \(\Lambda\)의 norm은

$$
\|\Lambda\|=\sup\{\|\Lambda x\|:x\in X,\ \|x\|\le1\}.
$$

\(\|\Lambda\|<\infty\)이면 \(\Lambda\)를 **bounded linear transformation**이라 한다. 이는 \(X\)의 unit ball을 \(Y\)의 반지름 \(\|\Lambda\|\)인 ball 안으로 보낸다.
:::

:::thm 5.4
normed linear space 사이의 linear map \(\Lambda: X\to Y\)에 대해 다음은 동치이다.

1. \(\Lambda\)는 bounded이다.
2. \(\Lambda\)는 continuous이다.
3. \(\Lambda\)는 \(X\)의 한 점에서 continuous이다.
:::

:::proof 1 ⇒ 2
\(x_1\ne x_2\)이면 \((x_1-x_2)/\|x_1-x_2\|\)가 unit vector이므로

$$
\|\Lambda x_1-\Lambda x_2\|=\|x_1-x_2\|\,\Big\|\Lambda\frac{x_1-x_2}{\|x_1-x_2\|}\Big\|\le\|\Lambda\|\,\|x_1-x_2\|\to0
$$

(\(x_1\to x_2\)). 따라서 \(\Lambda\)는 \(X\)에서 continuous이다.
:::

:::proof 2 ⇒ 3 ⇒ 1
2 ⇒ 3은 분명하다. \(\Lambda\)가 \(x_0\)에서 continuous이고 \(\varepsilon>0\)라 하자. \(\|x-x_0\|<\delta\)이면 \(\|\Lambda x-\Lambda x_0\|<\varepsilon\)인 \(\delta>0\)가 있다. 따라서 \(\|x\|<\delta\)이면 linearity에 의해

$$
\|\Lambda x\|=\|\Lambda(x+x_0)-\Lambda x_0\|<\varepsilon .
$$

\(\delta\)로 나누면 \(\|\Lambda(x/\delta)\|<\varepsilon/\delta\)이다. supremum을 취하면 \(\|\Lambda\|\le\varepsilon/\delta<\infty\). ∎
:::
