이 장은 Luenberger, Optimization by Vector Space Methods를 따른다. normed space에는 inner product가 없다. 그래도 minimum distance problem을 풀 수 있을까? dual space를 쓰면 가능하다.

:::def Dual space
\(X\)를 normed linear space라 하자. \(X\) 위의 모든 bounded linear functional의 공간을 \(X\)의 **dual**이라 하고 \(X^*\)로 쓴다. norm은

$$
\|f\|=\sup_{\|x\|\le1}|f(x)| .
$$

\(X^*\)의 원소는 \(x^*, x_1^*,x_2^*,\dots\)로 쓰고, \(x\in X\)에서의 값은 \(x^*(x)\) 또는 \(\langle x^*,x\rangle\)로 쓴다.
:::

:::thm
\(X^*\)는 Banach space이다.
:::

:::proof The candidate limit
\(X^*\)는 normed linear space이므로 completeness만 보이면 된다. \(\{x_n^*\}\)를 \(X^*\)의 Cauchy sequence라 하자. 각 \(x\in X\)에 대해

$$
|x_n^*(x)-x_m^*(x)|\le\|x_n^*-x_m^*\|\,\|x\|\to0\qquad(n,m\to\infty),
$$

이므로 \(x^*(x):=\lim_{n\to\infty}x_n^*(x)\)가 존재한다. 극한은 linear combination을 보존하므로 \(x^*\)는 linear이다.
:::

:::proof Boundedness and convergence in norm
\(\varepsilon>0\)에 대해, \(m,n\ge N\)과 모든 \(x\)에서 다음이 성립하는 \(N\)이 있다.

$$
|x_n^*(x)-x_m^*(x)|\le\varepsilon\|x\| .
$$

\(x\)를 고정하고 \(n\to\infty\)로 하면 \(|x^*(x)-x_m^*(x)|\le\varepsilon\|x\|\)이다. 따라서

$$
|x^*(x)|\le|x^*(x)-x_m^*(x)|+|x_m^*(x)|\le(\varepsilon+\|x_m^*\|)\,\|x\|,
$$

이므로 \(x^*\)는 bounded이고, \(m\ge N\)에서 \(\|x^*-x_m^*\|\le\varepsilon\)이다. ∎
:::

:::fix 교정
노트는 "\(\exists M<\infty\)"라고 적었는데 지수 \(N\)이다. 또 마지막 부등식은 "\(x_n^*\)의 연속성"이 아니라 \(x\)를 고정하고 \(n\to\infty\)로 보내서 얻는다.
:::
