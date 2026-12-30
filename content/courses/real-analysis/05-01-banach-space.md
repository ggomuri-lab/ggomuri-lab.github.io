---
chapter: Chapter 5. Examples of Banach Space Techniques
title: 5.1 Banach Spaces and Bounded Linear Maps
---
:::def 5.2 Normed linear space
A complex vector space \(X\) is a **normed linear space** if to each \(x\in X\) there is associated a nonnegative real number \(\|x\|\), the **norm** of \(x\), such that

1. \(\|x+y\|\le\|x\|+\|y\|\) for all \(x,y\in X\),
2. \(\|ax\|=|a|\,\|x\|\) for \(x\in X\) and every scalar \(a\),
3. \(\|x\|=0\) implies \(x=0\).
:::

Why a norm? A norm gives a metric \(\|x-y\|\), and a metric gives convergence.

:::def Banach space
A **Banach space** is a normed linear space which is **complete** in the metric defined by its norm: every Cauchy sequence converges in norm. By the triangle inequality,

$$
\|x-y\|\le\|x-z\|+\|z-y\|\qquad(x,y,z\in X),
$$

so \(\|x-y\|\) is indeed a metric.
:::

:::note
Every Hilbert space is a Banach space, with the norm induced by the inner product, \(\|x\|=\langle x,x\rangle^{1/2}\).
:::

:::def Bounded linear transformation
Let \(X,Y\) be normed linear spaces and \(\Lambda: X\to Y\) a linear transformation (operator, map). Its norm is

$$
\|\Lambda\|=\sup\{\|\Lambda x\|:x\in X,\ \|x\|\le1\}.
$$

If \(\|\Lambda\|<\infty\), \(\Lambda\) is a **bounded linear transformation**. It maps the unit ball of \(X\) into the ball of radius \(\|\Lambda\|\) in \(Y\).
:::

:::thm 5.4
For a linear map \(\Lambda: X\to Y\) between normed linear spaces the following are equivalent.

1. \(\Lambda\) is bounded.
2. \(\Lambda\) is continuous.
3. \(\Lambda\) is continuous at one point of \(X\).
:::

:::proof 1 ⇒ 2
For \(x_1\ne x_2\), since \((x_1-x_2)/\|x_1-x_2\|\) is a unit vector,

$$
\|\Lambda x_1-\Lambda x_2\|=\|x_1-x_2\|\,\Big\|\Lambda\frac{x_1-x_2}{\|x_1-x_2\|}\Big\|\le\|\Lambda\|\,\|x_1-x_2\|\to0
$$

as \(x_1\to x_2\). So \(\Lambda\) is continuous on \(X\).
:::

:::proof 2 ⇒ 3 ⇒ 1
2 ⇒ 3 is clear. Let \(\Lambda\) be continuous at \(x_0\), and \(\varepsilon>0\). There is \(\delta>0\) such that \(\|x-x_0\|<\delta\) implies \(\|\Lambda x-\Lambda x_0\|<\varepsilon\). So if \(\|x\|<\delta\), by linearity

$$
\|\Lambda x\|=\|\Lambda(x+x_0)-\Lambda x_0\|<\varepsilon .
$$

Dividing by \(\delta\), \(\|\Lambda(x/\delta)\|<\varepsilon/\delta\). Taking the supremum, \(\|\Lambda\|\le\varepsilon/\delta<\infty\). ∎
:::
