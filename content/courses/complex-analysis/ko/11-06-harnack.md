:::note Remark
- \(\log|z|\in h(\mathbb C\setminus\{0\})\)이지만 \(\operatorname{Re}f=\log|z|\)인 \(f\in H(\mathbb D\setminus\{0\})\)는 없다.
- region에서 holomorphic function 두 개의 real part가 같으면 두 function의 차는 constant이다 (C-R equation 또는 open mapping theorem).
:::

:::thm Harnack's inequality
\(u\in h(\mathbb D)\)이고 \(u\ge0\)이면 \(z\in\mathbb D\)에서

$$
\frac{1-|z|}{1+|z|}\,u(0)\le u(z)\le\frac{1+|z|}{1-|z|}\,u(0)
$$

(\(1\)은 disc의 radius, \(u(0)\)은 center에서의 값).
:::

:::proof
\(1-|z|\le|e^{it}-z|\le1+|z|\)이므로

$$
\frac{1-|z|}{1+|z|}\le P(z,e^{it})=\frac{1-|z|^2}{|e^{it}-z|^2}\le\frac{1+|z|}{1-|z|}.
$$

\(r\in(0,1)\)를 고정하고 \(u_r(z)=u(rz)\)라 하자 (domain을 약간 줄여서 사용). 그러면 \(u_r\in h(\mathbb D)\cap C(\bar{\mathbb D})\)이므로 Poisson formula (Theorem 11.9)와 \(u\ge0\)에 의해

$$
u_r(z)=\int_{-\pi}^{\pi}P(z,e^{it})\,u_r(e^{it})\,\frac{dt}{2\pi}\le\frac{1+|z|}{1-|z|}\int_{-\pi}^{\pi}u_r(e^{it})\,\frac{dt}{2\pi}.
$$

마지막 integral은 \(P[u_r](0)=u_r(0)=u(0)\)이다. \(r\to1\)로 보내면 \(u(z)\le\dfrac{1+|z|}{1-|z|}u(0)\)이다. 아래 inequality도 비슷하다. ∎
:::

:::fix 교정
노트는 upper bound의 근거를 \(|e^{it}-z|\ge(1-|z|)^2\)로 적었다. 필요한 것은 \(|e^{it}-z|\ge1-|z|\)이다. 또 "by CIF"라고 적은 식은 Poisson integral formula다.
:::

:::thm Theorem 11.11 (Harnack's theorem)
\(\Omega\)가 region이고 \(u_1,u_2,\dots\in h(\Omega)\)라 하자.

(a) \(\Omega\)에서 \(u_n\to u\) u.o.c.s.이면 \(u\in h(\Omega)\)이다.

(b) \(u_n\uparrow u\)이면 (i) \(\Omega\)에서 \(u=\infty\)이거나 (ii) \(\Omega\)에서 \(u_n\to u\) u.o.c.s.이다 (그리고 (a)에 의해 \(u\in h(\Omega)\)).
:::

:::proof (a)
\(\bar D(a;R)\subset\Omega\), \(z\in\mathbb D\)에서 \(v_n(z)=u_n(a+Rz)\)라 하자 (unit disc로 change of variables). 그러면 \(v_n\in h(\mathbb D)\cap C(\bar{\mathbb D})\)이므로

$$
v_n(z)=\int_{-\pi}^{\pi}P(z,e^{it})\,u_n(a+Re^{it})\,\frac{dt}{2\pi}.
$$

\(n\to\infty\)로 보낸다. circle 위에서 \(u_n\to u\) uniformly이므로

$$
u(a+Rz)=\int_{-\pi}^{\pi}P(z,e^{it})\,u(a+Re^{it})\,\frac{dt}{2\pi},
$$

이는 \(z\in\mathbb D\)에서 harmonic이다. 따라서 \(u\in h(D(a;R))\)이다.
:::

:::proof (b) \(A=\{u=\infty\}\)는 \(\emptyset\) 또는 \(\Omega\)
WLOG 모든 \(n\)에서 \(u_n\ge0\) (아니면 sequence가 증가하므로 \(u_n-u_1\ge0\)을 본다). \(\bar D(a;R)\subset\Omega\)라 하자. \(z\mapsto u_n(a+Rz)\)에 Harnack's inequality를 적용하고 \(w=Rz\)로 쓰면

$$
\frac{R-|w|}{R+|w|}\,u_n(a)\le u_n(a+w)\le\frac{R+|w|}{R-|w|}\,u_n(a)\qquad\forall w\in D(0;R).
$$

\(u=\sup_nu_n\)이라 하고 \(n\)에 대해 \(\sup\)을 취하면

$$
\frac{R-|w|}{R+|w|}\,u(a)\le u(a+w)\le\frac{R+|w|}{R-|w|}\,u(a).
$$

\(u(a)=\infty\)이면 왼쪽 inequality에서 \(D(a;R)\) 위에서 \(u=\infty\)이다. \(u(a)<\infty\)이면 오른쪽 inequality에서 \(D(a;R)\) 위에서 \(u<\infty\)이다. 따라서 \(A=\{a\in\Omega:u(a)=\infty\}\)와 \(B=\Omega\setminus A\)는 모두 open이다. connectedness에 의해 \(A=\emptyset\) 또는 \(A=\Omega\)이다.
:::

:::proof (b) \(u<\infty\)일 때 uniform convergence
\(B=\Omega\)라 하자. 각 \(u_n(x)\)는 증가하고 bounded이므로 \(u_n\to u\) pointwise이다. \(m>n\)이면 \(u_m-u_n\ge0\)은 harmonic이므로 Harnack에 의해 \(z\in D(0;R)\)에서

$$
u_m(a+z)-u_n(a+z)\le\frac{R+|z|}{R-|z|}\big(u_m(a)-u_n(a)\big).
$$

(\(u\)는 아직 harmonic인지 모르므로 \(u_m\)으로 먼저 쓰고) \(m\to\infty\)로 보낸다.

$$
u(a+z)-u_n(a+z)\le\frac{R+|z|}{R-|z|}\big(u(a)-u_n(a)\big).
$$

\(z\in D(0;R/2)\)이면 \(R-|z|\ge R/2\), \(R+|z|\le\frac32R\)이므로

$$
u(a+z)-u_n(a+z)\le3\big(u(a)-u_n(a)\big)\to0 .
$$

따라서 \(D(a;R/2)\)에서 \(u_n\to u\) uniformly이다. 모든 \(a\in\Omega\)가 이런 disc를 가지므로 compact subset에서 uniformly converge한다. ∎
:::

:::note The mean value property
\(u\in h(\mathbb D)\cap C(\bar{\mathbb D})\)이면

$$
u(0)=\int_{-\pi}^{\pi}u(e^{it})\,\frac{dt}{2\pi}\qquad(u(0)=P[u](0)).
$$

따라서 mean value property는 harmonic function에도 성립한다(change of variables하면 임의의 disc에서 성립).
:::
