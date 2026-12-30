:::def 11.1 The operators \(\partial,\ \bar\partial\)

$$
\partial=\frac12\Big(\frac{\partial}{\partial x}-i\frac{\partial}{\partial y}\Big),\qquad\bar\partial=\frac12\Big(\frac{\partial}{\partial x}+i\frac{\partial}{\partial y}\Big).
$$

(\(\partial\)는 "디"라고 읽는다. 또는 "라운드".)
:::

\(f: \Omega\to\mathbb C\)가 "\(C^1\)" (\(x,y\)에 대해 continuously differentiable)라 하자. \(0\in\Omega\), \(f(0)=0\)이라 가정한다. 그러면 \(z\ne0\)에 대해

$$
\frac{f(z)}{z}=\partial f(0)+\bar\partial f(0)\,\frac{\bar z}{z}+\eta(z),\qquad\eta(z)\to0\ \text{as}\ z\to0 .
$$

:::note \(\bar z/z\)는 방향마다 값이 다르다
\(z\in\mathbb R\)이면 \(\bar z/z=1\)이고, \(\operatorname{Re}z=0,\ \operatorname{Im}z\ne0\)이면 \(\bar z/z=-1\)이다. 따라서 \(f'(0)\)이 존재 \(\iff\) \(\bar\partial f(0)=0\).
:::

일반적으로 \(z\in\Omega\)에 대해 \(f'(z)\)가 존재 \(\iff\) \(\bar\partial f(z)=0\), 즉 **Cauchy–Riemann equation**이다. \(f=u+iv\)로 두면

$$
\frac{\partial f}{\partial x}+i\frac{\partial f}{\partial y}=0\iff\begin{cases}u_x-v_y=0,\\ v_x+u_y=0.\end{cases}
$$

:::fix 교정
노트의 둘째 식은 \(v_x-u_y=0\)이다. \((u_x+iv_x)+i(u_y+iv_y)\)의 imaginary part는 \(v_x+u_y\)이다.
:::

:::thm Theorem 11.2 (\(C^1\)이 중요하다)
\(f: \Omega\to\mathbb C\)가 \(C^1\)이라 하자.

(1) \(f\in H(\Omega)\iff\Omega\)에서 \(\bar\partial f=0\).

(2) \(f\in H(\Omega)\)이면 \(f'=\partial f\).
:::

:::note 이 theorem이 내포하는 사실
\(\mathbb R^2\)에서 \(x,y\)가 독립적인 component이듯이, \(\mathbb C\)에서는 \(z,\bar z\)를 독립적인 component처럼 다룰 수 있고 \(\dfrac{\partial}{\partial z}=\partial\), \(\dfrac{\partial}{\partial\bar z}=\bar\partial\)이다. 따라서 holomorphic function은 \(\bar z\)에 의존하지 않는다(\(\bar z\)가 살아 있으면 \(\bar\partial f\ne0\)).
:::

:::note Remark

$$
x=\frac{z+\bar z}{2},\qquad y=\frac{z-\bar z}{2i}\qquad\Longrightarrow\qquad F(x,y)=\hat F(z,\bar z).
$$
:::
