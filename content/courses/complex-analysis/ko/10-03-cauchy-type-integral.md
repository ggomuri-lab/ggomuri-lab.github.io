:::thm Theorem 10.7
\(X\)를 measurable space, \(\mu\)를 \(X\) 위의 complex (finite) measure, \(\varphi:X\to\mathbb C\)를 \(\varphi(X)\cap\Omega=\emptyset\)인 measurable function이라 하자 (즉 모든 \(\zeta\in X\), \(z\in\Omega\)에서 \(\varphi(\zeta)-z\ne0\)). 그러면

$$
f(z):=\int_X\frac{d\mu(\zeta)}{\varphi(\zeta)-z}
$$

는 power series로 표현된다. 따라서 \(f\in H(\Omega)\)이다.
:::

:::proof
\(a\in\Omega\)를 잡고 \(D(a;r)\subset\Omega\)인 \(r>0\)를 택한다 (\(\Omega\)는 open). \(\varphi(X)\cap\Omega=\emptyset\)이므로 모든 \(\zeta\in X\)에서 \(|\varphi(\zeta)-a|\ge r\)이다. 따라서

$$
\left|\frac{z-a}{\varphi(\zeta)-a}\right|\le\frac{|z-a|}{r}<1,\qquad z\in D(a;r).
$$

그러므로

$$
\frac{1}{\varphi(\zeta)-z}=\frac{1}{\varphi(\zeta)-a+a-z}=\frac{1}{\varphi(\zeta)-a}\cdot\frac{1}{1-\dfrac{z-a}{\varphi(\zeta)-a}},
$$

geometric series에 의해

$$
\frac{1}{\varphi(\zeta)-z}=\frac{1}{\varphi(\zeta)-a}\sum_{n=0}^{\infty}\Big(\frac{z-a}{\varphi(\zeta)-a}\Big)^n
=\sum_{n=0}^{\infty}\frac{(z-a)^n}{(\varphi(\zeta)-a)^{n+1}} .
$$

이 series는 고정한 각 \(z\in D(a;r)\)에 대해 \(X\)에서 uniformly converge한다. 따라서

$$
f(z)=\int_X\sum_{n=0}^{\infty}\frac{(z-a)^n}{(\varphi(\zeta)-a)^{n+1}}\,d\mu(\zeta)
\overset{\text{LDCT}}{=}\sum_{n=0}^{\infty}\left(\int_X\frac{d\mu(\zeta)}{(\varphi(\zeta)-a)^{n+1}}\right)(z-a)^n,
$$

즉 power series이다. coefficient는 bounded이다.

$$
\left|\int_X\frac{d\mu(\zeta)}{(\varphi(\zeta)-a)^{n+1}}\right|\le\frac{|\mu|(X)}{r^{n+1}},\qquad n=0,1,2,\dots \qquad ∎
$$
:::

:::fix 교정
\(\mu\)가 complex measure이므로 coefficient의 upper bound는 \(\mu(X)\)가 아니라 total variation \(|\mu|(X)\)로 적는다.
:::

:::note 이 장의 첫 번째 목표
"모든 \(f\in H(\Omega)\)는 \(\Omega\)에서 power series로 표현된다."
:::
