---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.3 Holomorphic Functions Defined by Integrals
---
:::thm Theorem 10.7
Let \(X\) be a measurable space, \(\mu\) a complex (finite) measure on \(X\), and \(\varphi:X\to\mathbb C\) measurable with \(\varphi(X)\cap\Omega=\emptyset\) (that is, \(\varphi(\zeta)-z\ne0\) for all \(\zeta\in X\), \(z\in\Omega\)). Then

$$
f(z):=\int_X\frac{d\mu(\zeta)}{\varphi(\zeta)-z}
$$

is representable by a power series. Thus \(f\in H(\Omega)\).
:::

:::proof
Let \(a\in\Omega\) and choose \(r>0\) with \(D(a;r)\subset\Omega\) (\(\Omega\) is open). Note that \(|\varphi(\zeta)-a|\ge r\) for every \(\zeta\in X\), \(\because\ \varphi(X)\cap\Omega=\emptyset\). Therefore

$$
\left|\frac{z-a}{\varphi(\zeta)-a}\right|\le\frac{|z-a|}{r}<1,\qquad z\in D(a;r).
$$

Hence

$$
\frac{1}{\varphi(\zeta)-z}=\frac{1}{\varphi(\zeta)-a+a-z}=\frac{1}{\varphi(\zeta)-a}\cdot\frac{1}{1-\dfrac{z-a}{\varphi(\zeta)-a}},
$$

and by the geometric series,

$$
\frac{1}{\varphi(\zeta)-z}=\frac{1}{\varphi(\zeta)-a}\sum_{n=0}^{\infty}\Big(\frac{z-a}{\varphi(\zeta)-a}\Big)^n
=\sum_{n=0}^{\infty}\frac{(z-a)^n}{(\varphi(\zeta)-a)^{n+1}} .
$$

The series converges uniformly on \(X\) for every fixed \(z\in D(a;r)\). Therefore

$$
f(z)=\int_X\sum_{n=0}^{\infty}\frac{(z-a)^n}{(\varphi(\zeta)-a)^{n+1}}\,d\mu(\zeta)
\overset{\text{LDCT}}{=}\sum_{n=0}^{\infty}\left(\int_X\frac{d\mu(\zeta)}{(\varphi(\zeta)-a)^{n+1}}\right)(z-a)^n,
$$

a power series. The coefficients are bounded:

$$
\left|\int_X\frac{d\mu(\zeta)}{(\varphi(\zeta)-a)^{n+1}}\right|\le\frac{|\mu|(X)}{r^{n+1}},\qquad n=0,1,2,\dots \qquad ∎
$$
:::

:::fix 교정
\(\mu\)가 complex measure이므로 coefficient의 upper bound는 \(\mu(X)\)가 아니라 total variation \(|\mu|(X)\)로 적는다.
:::

:::note 이 장의 첫 번째 목표
"Every \(f\in H(\Omega)\) is representable by power series in \(\Omega\)."
:::
