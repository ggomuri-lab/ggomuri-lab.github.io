---
chapter: Chapter 5. Dual Spaces (Luenberger)
title: Basic Concepts of the Dual Space
---
This chapter follows Luenberger, Optimization by Vector Space Methods. A normed space has no inner product. Can we still solve minimum distance problems? Yes, by using the dual space.

:::def Dual space
Let \(X\) be a normed linear space. The space of all bounded linear functionals on \(X\) is the **dual** of \(X\), denoted \(X^*\), with the norm

$$
\|f\|=\sup_{\|x\|\le1}|f(x)| .
$$

Elements of \(X^*\) are written \(x^*, x_1^*,x_2^*,\dots\), and the value at \(x\in X\) is written \(x^*(x)\) or \(\langle x^*,x\rangle\).
:::

:::thm
\(X^*\) is a Banach space.
:::

:::proof The candidate limit
\(X^*\) is a normed linear space, so only completeness is needed. Let \(\{x_n^*\}\) be a Cauchy sequence in \(X^*\). For each \(x\in X\),

$$
|x_n^*(x)-x_m^*(x)|\le\|x_n^*-x_m^*\|\,\|x\|\to0\qquad(n,m\to\infty),
$$

so \(x^*(x):=\lim_{n\to\infty}x_n^*(x)\) exists. Limits preserve linear combinations, so \(x^*\) is linear.
:::

:::proof Boundedness and convergence in norm
Given \(\varepsilon>0\) there is \(N\) such that for \(m,n\ge N\) and all \(x\),

$$
|x_n^*(x)-x_m^*(x)|\le\varepsilon\|x\| .
$$

Letting \(n\to\infty\) with \(x\) fixed, \(|x^*(x)-x_m^*(x)|\le\varepsilon\|x\|\). Hence

$$
|x^*(x)|\le|x^*(x)-x_m^*(x)|+|x_m^*(x)|\le(\varepsilon+\|x_m^*\|)\,\|x\|,
$$

so \(x^*\) is bounded, and \(\|x^*-x_m^*\|\le\varepsilon\) for \(m\ge N\). ∎
:::

:::fix 교정
노트는 "\(\exists M<\infty\)"라고 적었는데 지수 \(N\)이다. 또 마지막 부등식은 "\(x_n^*\)의 연속성"이 아니라 \(x\)를 고정하고 \(n\to\infty\)로 보내서 얻는다.
:::
