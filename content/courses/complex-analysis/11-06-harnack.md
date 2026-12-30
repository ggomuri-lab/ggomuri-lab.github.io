---
chapter: Chapter 11. Harmonic Functions
title: 11.6 Harnack's Inequality and Harnack's Theorem
---
:::note Remark
- \(\log|z|\in h(\mathbb C\setminus\{0\})\), but there is no \(f\in H(\mathbb D\setminus\{0\})\) with \(\operatorname{Re}f=\log|z|\).
- region에서 holomorphic function 두 개의 real part가 같으면 두 function의 차는 constant이다 (C-R equation 또는 open mapping theorem).
:::

:::thm Harnack's inequality
If \(u\in h(\mathbb D)\) and \(u\ge0\), then for \(z\in\mathbb D\),

$$
\frac{1-|z|}{1+|z|}\,u(0)\le u(z)\le\frac{1+|z|}{1-|z|}\,u(0)
$$

(\(1\)은 disc의 radius, \(u(0)\)은 center에서의 값).
:::

:::proof
Since \(1-|z|\le|e^{it}-z|\le1+|z|\),

$$
\frac{1-|z|}{1+|z|}\le P(z,e^{it})=\frac{1-|z|^2}{|e^{it}-z|^2}\le\frac{1+|z|}{1-|z|}.
$$

Fix \(r\in(0,1)\) and let \(u_r(z)=u(rz)\) (domain을 약간 줄여서 사용). Then \(u_r\in h(\mathbb D)\cap C(\bar{\mathbb D})\), so by the Poisson formula (Theorem 11.9), and since \(u\ge0\),

$$
u_r(z)=\int_{-\pi}^{\pi}P(z,e^{it})\,u_r(e^{it})\,\frac{dt}{2\pi}\le\frac{1+|z|}{1-|z|}\int_{-\pi}^{\pi}u_r(e^{it})\,\frac{dt}{2\pi}.
$$

The last integral is \(P[u_r](0)=u_r(0)=u(0)\). Letting \(r\to1\) gives \(u(z)\le\dfrac{1+|z|}{1-|z|}u(0)\). The lower inequality is similar. ∎
:::

:::fix 교정
노트는 upper bound의 근거를 \(|e^{it}-z|\ge(1-|z|)^2\)로 적었다. 필요한 것은 \(|e^{it}-z|\ge1-|z|\)이다. 또 "by CIF"라고 적은 식은 Poisson integral formula다.
:::

:::thm Theorem 11.11 (Harnack's theorem)
Let \(\Omega\) be a region and \(u_1,u_2,\dots\in h(\Omega)\).

(a) If \(u_n\to u\) u.o.c.s. of \(\Omega\), then \(u\in h(\Omega)\).

(b) If \(u_n\uparrow u\), then either (i) \(u=\infty\) on \(\Omega\), or (ii) \(u_n\to u\) u.o.c.s. of \(\Omega\) (and \(u\in h(\Omega)\) by (a)).
:::

:::proof (a)
Let \(\bar D(a;R)\subset\Omega\) and \(v_n(z)=u_n(a+Rz)\) for \(z\in\mathbb D\) (unit disc로 change of variables). Then \(v_n\in h(\mathbb D)\cap C(\bar{\mathbb D})\), so

$$
v_n(z)=\int_{-\pi}^{\pi}P(z,e^{it})\,u_n(a+Re^{it})\,\frac{dt}{2\pi}.
$$

Let \(n\to\infty\). Since \(u_n\to u\) uniformly on the circle,

$$
u(a+Rz)=\int_{-\pi}^{\pi}P(z,e^{it})\,u(a+Re^{it})\,\frac{dt}{2\pi},
$$

which is harmonic in \(z\in\mathbb D\). So \(u\in h(D(a;R))\).
:::

:::proof (b) \(A=\{u=\infty\}\) is \(\emptyset\) or \(\Omega\)
WLOG \(u_n\ge0\) for all \(n\) (otherwise consider \(u_n-u_1\ge0\), since the sequence increases). Let \(\bar D(a;R)\subset\Omega\). Applying Harnack's inequality to \(z\mapsto u_n(a+Rz)\) and writing \(w=Rz\),

$$
\frac{R-|w|}{R+|w|}\,u_n(a)\le u_n(a+w)\le\frac{R+|w|}{R-|w|}\,u_n(a)\qquad\forall w\in D(0;R).
$$

With \(u=\sup_nu_n\), taking \(\sup\) over \(n\),

$$
\frac{R-|w|}{R+|w|}\,u(a)\le u(a+w)\le\frac{R+|w|}{R-|w|}\,u(a).
$$

If \(u(a)=\infty\), the left inequality gives \(u=\infty\) on \(D(a;R)\). If \(u(a)<\infty\), the right one gives \(u<\infty\) on \(D(a;R)\). So \(A=\{a\in\Omega:u(a)=\infty\}\) and \(B=\Omega\setminus A\) are both open. By connectedness, \(A=\emptyset\) or \(A=\Omega\).
:::

:::proof (b) uniform convergence when \(u<\infty\)
Suppose \(B=\Omega\). Each \(u_n(x)\) increases and is bounded, so \(u_n\to u\) pointwise. For \(m>n\), \(u_m-u_n\ge0\) is harmonic, so by Harnack, for \(z\in D(0;R)\),

$$
u_m(a+z)-u_n(a+z)\le\frac{R+|z|}{R-|z|}\big(u_m(a)-u_n(a)\big).
$$

(\(u\)는 아직 harmonic인지 모르므로 \(u_m\)으로 먼저 쓰고) let \(m\to\infty\):

$$
u(a+z)-u_n(a+z)\le\frac{R+|z|}{R-|z|}\big(u(a)-u_n(a)\big).
$$

For \(z\in D(0;R/2)\) we have \(R-|z|\ge R/2\) and \(R+|z|\le\frac32R\), so

$$
u(a+z)-u_n(a+z)\le3\big(u(a)-u_n(a)\big)\to0 .
$$

Hence \(u_n\to u\) uniformly on \(D(a;R/2)\). Every \(a\in\Omega\) has such a disc, so the convergence is uniform on compact subsets. ∎
:::

:::note The mean value property
\(u\in h(\mathbb D)\cap C(\bar{\mathbb D})\)이면

$$
u(0)=\int_{-\pi}^{\pi}u(e^{it})\,\frac{dt}{2\pi}\qquad(u(0)=P[u](0)).
$$

따라서 mean value property는 harmonic function에도 성립한다(change of variables하면 임의의 disc에서 성립).
:::
