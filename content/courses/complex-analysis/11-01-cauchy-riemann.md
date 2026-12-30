---
chapter: Chapter 11. Harmonic Functions
title: 11.1 The Cauchy–Riemann Equations
---
:::def 11.1 The operators \(\partial,\ \bar\partial\)

$$
\partial=\frac12\Big(\frac{\partial}{\partial x}-i\frac{\partial}{\partial y}\Big),\qquad\bar\partial=\frac12\Big(\frac{\partial}{\partial x}+i\frac{\partial}{\partial y}\Big).
$$

(\(\partial\)는 "디"라고 읽는다. 또는 "라운드".)
:::

Let \(f: \Omega\to\mathbb C\) be "\(C^1\)" (continuously differentiable in \(x,y\)). Assume \(0\in\Omega\) and \(f(0)=0\). Then for \(z\ne0\),

$$
\frac{f(z)}{z}=\partial f(0)+\bar\partial f(0)\,\frac{\bar z}{z}+\eta(z),\qquad\eta(z)\to0\ \text{as}\ z\to0 .
$$

:::note \(\bar z/z\)는 방향마다 값이 다르다
\(z\in\mathbb R\)이면 \(\bar z/z=1\)이고, \(\operatorname{Re}z=0,\ \operatorname{Im}z\ne0\)이면 \(\bar z/z=-1\)이다. 따라서 \(f'(0)\)이 존재 \(\iff\) \(\bar\partial f(0)=0\).
:::

In general, for \(z\in\Omega\): \(f'(z)\) exists \(\iff\) \(\bar\partial f(z)=0\), the **Cauchy–Riemann equation**. Put \(f=u+iv\):

$$
\frac{\partial f}{\partial x}+i\frac{\partial f}{\partial y}=0\iff\begin{cases}u_x-v_y=0,\\ v_x+u_y=0.\end{cases}
$$

:::fix 교정
노트의 둘째 식은 \(v_x-u_y=0\)이다. \((u_x+iv_x)+i(u_y+iv_y)\)의 imaginary part는 \(v_x+u_y\)이다.
:::

:::thm Theorem 11.2 (\(C^1\)이 중요하다)
Let \(f: \Omega\to\mathbb C\) be \(C^1\).

(1) \(f\in H(\Omega)\iff\bar\partial f=0\) on \(\Omega\).

(2) If \(f\in H(\Omega)\), then \(f'=\partial f\).
:::

:::note 이 theorem이 내포하는 사실
\(\mathbb R^2\)에서 \(x,y\)가 독립적인 component이듯이, \(\mathbb C\)에서는 \(z,\bar z\)를 독립적인 component처럼 다룰 수 있고 \(\dfrac{\partial}{\partial z}=\partial\), \(\dfrac{\partial}{\partial\bar z}=\bar\partial\)이다. 따라서 holomorphic function은 \(\bar z\)에 의존하지 않는다(\(\bar z\)가 살아 있으면 \(\bar\partial f\ne0\)).
:::

:::note Remark

$$
x=\frac{z+\bar z}{2},\qquad y=\frac{z-\bar z}{2i}\qquad\Longrightarrow\qquad F(x,y)=\hat F(z,\bar z).
$$
:::
