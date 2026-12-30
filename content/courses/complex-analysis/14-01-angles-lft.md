---
chapter: Chapter 14. Conformal Mapping
title: 14.1 Preservation of Angles and Linear Fractional Transformations
---
:::def Definition 14.1 (preservation of angles)
A point \(z\ne0\) determines a **direction** from the origin, \(A[z]=\dfrac{z}{|z|}\in\mathbb T\).

Let \(f: \Omega\to\mathbb C\) (\(\Omega\) a region), \(z_0\in\Omega\), and suppose \(D'(z_0;r)\subset\Omega\) with \(f(z)\ne f(z_0)\) there. \(f\) **preserves angles** at \(z_0\) if

$$
\lim_{r\to0}e^{-i\theta}A\big[f(z_0+re^{i\theta})-f(z_0)\big]\qquad(r>0)
$$

exists and is independent of \(\theta\).
:::

:::note
region의 모든 점에서 angle을 보존하는 성질은 derivative가 \(\Omega\)에서 \(0\)이 아닌 holomorphic function의 특징이다. 이것이 derivative가 사라지지 않는 holomorphic function을 **conformal mapping**이라 부르는 이유다.
:::

:::def Definition 14.3 (linear fractional transformation)
For \(a,b,c,d\in\mathbb C\) with \(ad-bc\ne0\),

$$
z\mapsto\frac{az+b}{cz+d}
$$

is a **linear fractional transformation**.
:::

It is a mapping \(S^2\to S^2\), and it is **bijective**.

:::fix 교정
노트에는 "\(\infty\mapsto\infty\)"라고 적혀 있다. \(c\ne0\)이면 \(\infty\mapsto a/c\), \(-d/c\mapsto\infty\)이다. \(c=0\)일 때만 \(\infty\mapsto\infty\)이다.
:::

:::thm
Every linear fractional transformation is a composition of the following types:

(a) translations \(z\mapsto z+b\),

(b) rotations \(z\mapsto az\), \(|a|=1\),

(c) homotheties \(z\mapsto rz\), \(r>0\),

(d) inversion \(z\mapsto1/z\).
:::
