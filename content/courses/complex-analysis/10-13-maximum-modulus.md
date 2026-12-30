---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.13 Maximum Modulus Principle and Liouville's Theorem
---
:::thm Theorem 10.24 (maximum modulus theorem)
Let \(\Omega\) be a region and \(f\in H(\Omega)\). If \(|f|\) has a maximum (in \(\Omega\)), then \(f\) is constant on \(\Omega\).
:::

:::proof
Suppose \(|f|\) has a local maximum at \(z_0\in\Omega\). For all small \(r>0\) (by MVP),

$$
f(z_0)=\frac{1}{2\pi}\int_0^{2\pi}f(z_0+re^{i\theta})\,d\theta,
$$

and \(|f(z_0)|^2\ge|f(z_0+re^{i\theta})|^2\). Using Parseval's identity,

$$
|f(z_0)|^2\ge\frac{1}{2\pi}\int_0^{2\pi}|f(z_0+re^{i\theta})|^2d\theta
=\sum_{n=0}^{\infty}\left|\frac{f^{(n)}(z_0)}{n!}\right|^2r^{2n}
=|f(z_0)|^2+\sum_{n=1}^{\infty}\left|\frac{f^{(n)}(z_0)}{n!}\right|^2r^{2n}.
$$

Therefore \(f^{(n)}(z_0)=0\) for \(n=1,2,3,\dots\), so \(f=f(z_0)\) in \(D(z_0;r)\), and by the identity theorem \(f\equiv f(z_0)\). ∎
:::

:::thm Corollary
If \(|f|\) is constant on a region \(\Omega\) (\(f\in H(\Omega)\)), then \(f\) is constant on \(\Omega\).
:::

:::thm Theorem 10.23 (Liouville)
Every bounded entire function is constant.
:::

:::proof
Suppose \(|f|\le M\) on \(\mathbb C\). For any \(r>0\), with \(a=0\), Parseval's identity gives

$$
M^2\ge\frac{1}{2\pi}\int_0^{2\pi}|f(re^{i\theta})|^2d\theta=\sum_{n=0}^{\infty}\left|\frac{f^{(n)}(0)}{n!}\right|^2r^{2n}.
$$

As \(r\to\infty\) the right side stays bounded, so \(f^{(n)}(0)=0\) for all \(n\ge1\). Hence \(f(z)=f(0)\). ∎
:::

:::fix 교정
노트는 "\(M^2\ge|f(0)|^2=\frac{1}{2\pi}\int|f|^2\) (by MVP)"로 적었다. mean value property는 \(f\) 자체에 대한 등식이고 \(|f(0)|^2\)에는 inequality \(\le\)만 성립한다. 필요한 것은 \(M^2\ge\frac1{2\pi}\int|f|^2\)이다.
:::

:::thm Theorem 10.25 (fundamental theorem of algebra)
Every complex polynomial of degree \(n\) has exactly \(n\) zeros, counting multiplicity.
:::

:::proof
Let \(P(z)=a_nz^n+a_{n-1}z^{n-1}+\dots+a_0\) with \(a_n\ne0\), \(n\ge1\). Then

$$
|P(z)|\ge|z|^n\left(|a_n|-\frac{|a_{n-1}|}{|z|}-\dots-\frac{|a_1|}{|z|^{n-1}}-\frac{|a_0|}{|z|^n}\right)\longrightarrow\infty\quad\text{as }|z|\to\infty .
$$

Choose \(r>0\) with \(\min_{|z|=r}|P(z)|>|P(0)|\). If \(P\) had no zero, then \(f=1/P\) would be entire with \(|f(0)|>\max_{|z|=r}|f(z)|\), contradicting the maximum modulus theorem (entire function이 constant이 아니면 maximum를 가질 수 없다). Hence \(P\) has at least one zero:

$$
P(z)=(z-z_1)\,Q(z),\qquad\deg Q=n-1 .
$$

Continuing with the same reasoning, \(P(z)=a_n(z-z_1)(z-z_2)\cdots(z-z_n)\). ∎
:::

:::fix 교정
노트의 아래로부터의 평가에는 괄호 안이 \(+\)로 되어 있다. lower bound는 triangle inequality에 따라 \(|a_n|\)에서 나머지를 **빼야** 한다.
:::

:::thm Theorem 10.26 (Cauchy estimates)
If \(f\in H(\bar D(a;r))\), then

$$
\left|\frac{f^{(n)}(a)}{n!}\right|\le\frac{1}{r^n}\max_{|z-a|=r}|f(z)| .
$$
:::

:::proof
By Parseval's identity, with \(z=a+re^{i\theta}\),

$$
\sum_{n=0}^{\infty}\left|\frac{f^{(n)}(a)}{n!}\right|^2r^{2n}=\frac{1}{2\pi}\int_0^{2\pi}|f(a+re^{i\theta})|^2d\theta\le\max_{|z-a|=r}|f(z)|^2 .
$$

Each term is at most the sum, so \(\left|\dfrac{f^{(n)}(a)}{n!}\right|r^n\le\max_{|z-a|=r}|f(z)|\). ∎
:::

:::note Remark (maximum modulus on the boundary)
Suppose \(\Omega\) is bounded and connected (open), \(f\in H(\Omega)\cap C(\bar\Omega)\). Since \(f\) is continuous on \(\bar\Omega\), \(|f|\) has a max on \(\bar\Omega\), and it must be attained on \(\partial\Omega\) (interior에서 최대면 constant). Hence

$$
\max_{\bar\Omega}|f|=\max_{\partial\Omega}|f| .
$$
:::
