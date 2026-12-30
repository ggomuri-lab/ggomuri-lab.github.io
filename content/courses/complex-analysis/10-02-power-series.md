---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.2 Power Series
---
:::def 10.5 Power series
Fix \(a\in\mathbb C\). A power series is

$$
\sum_{n=0}^{\infty}c_n(z-a)^n,\qquad z\in\mathbb C. \tag{*}
$$
:::

## Basic properties

:::thm (1) Radius of convergence
There is a unique \(R\in[0,\infty]\) such that

(i) if \(R>0\), the series converges absolutely and uniformly on \(\bar D(a;r)\) for every \(r\in(0,R)\),

(ii) the series diverges on \(\mathbb C\setminus\bar D(a;R)\).

\(R\) is called the **radius of convergence**.
:::

:::fix 교정
노트의 (ii)에는 \(\mathbb C\setminus\bar D(a;r)\)로 적혀 있다. divergence region은 radius \(R\)의 closed disc 바깥이다.
:::

:::proof Root test (Hadamard formula)
The series converges when

$$
\limsup_{n\to\infty}\big|c_n(z-a)^n\big|^{1/n}<1
\;\Longrightarrow\;
|z-a|\,\limsup_{n\to\infty}|c_n|^{1/n}<1
\;\Longrightarrow\;
|z-a|<\frac{1}{\limsup_{n\to\infty}|c_n|^{1/n}}=R .
$$

This is the **Hadamard formula**.
:::

:::fix 교정
노트에는 absolute value 기호가 생략돼 있다. \(c_n\)과 \(z-a\)는 complex number이므로 \(|c_n|\), \(|z-a|\)로 적어야 inequality가 성립한다.
:::

:::thm (2) Term-by-term differentiation
If \(f(z)=\sum_{n=0}^\infty c_n(z-a)^n\) for \(z\in D(a;R)\), then

$$
f'(z)=\sum_{n=1}^{\infty}nc_n(z-a)^{n-1},\qquad z\in D(a;R)
$$

(term-by-term differentiation, \(\because\) the series converges uniformly).
:::

:::proof \(f'\) has the same radius of convergence
Write \(f'(z)=\sum_{n=0}^{\infty}(n+1)c_{n+1}(z-a)^n\). By the root test,

$$
\limsup_{n\to\infty}\big|(n+1)c_{n+1}(z-a)^n\big|^{1/n}
=|z-a|\,\limsup_{n\to\infty}\big|(n+1)c_{n+1}\big|^{1/n}<1,
$$

so

$$
|z-a|<\frac{1}{\limsup\limits_{n\to\infty}\big|(n+1)c_{n+1}\big|^{1/n}}
=\frac{1}{\limsup\limits_{n\to\infty}|c_{n+1}|^{1/n}}=R,
$$

because \(\lim_{n\to\infty}(n+1)^{1/n}=1\). Hence \(f'\) has the same radius of convergence as \(f\). ∎
:::

:::thm (3) Higher derivatives and uniqueness of coefficients
For \(f\) as in (2) and \(k=1,2,3,\dots\),

$$
f^{(k)}(z)=\sum_{n=k}^{\infty}n(n-1)\cdots(n-k+1)\,c_n(z-a)^{n-k},\qquad z\in D(a;R).
$$

In particular,

$$
c_k=\frac{f^{(k)}(a)}{k!},\qquad k=0,1,2,\dots,
$$

so that for each \(a\in\Omega\) there is a **unique** sequence \(\{c_n\}\) for which \((*)\) holds.
:::
