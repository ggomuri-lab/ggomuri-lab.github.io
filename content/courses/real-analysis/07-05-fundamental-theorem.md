---
chapter: Chapter 7. Differentiation
title: 7.3 The Fundamental Theorem of Calculus
---
On \([a,b]\subset\mathbb R\) the classical theorem says:

1. if \(f\) is continuous and \(F(x)=\int_a^xf(t)\,dt\), then \(F'(x)=f(x)\);
2. if \(F'\) is continuous, then \(F(x)-F(a)=\int_a^xF'(t)\,dt\).

We want to extend this to the Lebesgue integral. (1) Is it enough to assume \(f'\in L^1\) instead of \(f'\) continuous? (2) If \(f\) is continuous and differentiable at almost every point of \([a,b]\), does \(f(x)-f(a)=\int_a^xf'\) hold? Both can fail.

:::fix 교정
노트의 (1), (2)는 \(f\)와 \(F\)가 섞여 "\(f(x)-f(a)=\int_a^xF(t)\,dt\)"로 적혀 있다. 위의 두 진술이 맞는 형태이다.
:::

:::ex A derivative which is not integrable
Let \(f(x)=x^2\sin(1/x^2)\) for \(x\ne0\), \(f(0)=0\), on \([0,1]\). \(f\) is differentiable at every point, but \(f'\notin L^1\).
:::

:::proof
For \(x>0\),

$$
f'(x)=2x\sin\frac{1}{x^2}-\frac2x\cos\frac{1}{x^2},
$$

so \(|f'(x)|\ge\frac2x\big|\cos\frac{1}{x^2}\big|-2x\). With \(u=1/x^2\),

$$
\int_0^1\frac2x\Big|\cos\frac{1}{x^2}\Big|\,dx=\int_1^{\infty}\frac{|\cos u|}{u}\,du=\infty.
$$

Hence \(\int_0^1|f'|\,dx=\infty\). ∎
:::

:::fix 교정
노트는 \(|f'(x)|\ge-2x+\frac2x\)를 썼는데, \(\cos(1/x^2)=0\)인 점에서 성립하지 않는다. \(|\cos|\)를 남기고 치환해야 한다.
:::

:::ex The Cantor function
The Cantor function on \([0,1]\), constant on each interval removed from the Cantor set, is continuous and has derivative \(0\) a.e., but \(f(1)-f(0)=1\ne0=\int_0^1f'\,dm\).
:::

:::def 7.17 Absolute continuity of functions
\(f:I\to\mathbb C\) is **absolutely continuous** (AC) on \(I\) if for every \(\varepsilon>0\) there is \(\delta>0\) such that for every \(n\) and every disjoint collection of segments \((\alpha_1,\beta_1),\dots,(\alpha_n,\beta_n)\) in \(I\) with \(\sum(\beta_i-\alpha_i)<\delta\),

$$
\sum_{i=1}^{n}|f(\beta_i)-f(\alpha_i)|<\varepsilon .
$$

With \(n=1\) we see that an AC function is continuous.
:::

:::thm 7.18
Let \(I=[a,b]\) and \(f:I\to\mathbb R\) be continuous and nondecreasing. The following are equivalent.

1. (a) \(f\) is AC on \(I\).
2. (b) \(f\) maps sets of measure \(0\) to sets of measure \(0\).
3. (c) \(f\) is differentiable a.e. on \(I\), \(f'\in L^1\), and \(f(x)-f(a)=\int_a^xf'(t)\,dt\) for \(a\le x\le b\).
:::

:::fix 교정
노트는 가정을 \(f\in C^1(I)\)로 적었다. 정리의 가정은 continuous이고 nondecreasing이다. \(C^1\)이면 (a)~(c)가 모두 자동이라 정리에 내용이 없어진다.
:::

:::thm 7.20
If \(f:I\to\mathbb R\) is AC, then \(f\) is differentiable a.e. on \(I\), \(f'\in L^1(m)\), and

$$
f(x)-f(a)=\int_a^xf'(t)\,dt\qquad(a\le x\le b).
$$
:::

:::thm 7.21
If \(f:[a,b]\to\mathbb R\) is differentiable at **every** point of \([a,b]\) and \(f'\in L^1\) on \([a,b]\), then

$$
f(x)-f(a)=\int_a^xf'(t)\,dt\qquad(a\le x\le b).
$$
:::
