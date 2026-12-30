---
chapter: Chapter 15. Zeros of Holomorphic Functions
title: 15.2 The Weierstrass Factorization Theorem
---
:::def Definition 15.7 (elementary factors)
\(E_0(z)=1-z\), and for \(p=1,2,3,\dots\)

$$
E_p(z)=(1-z)\exp\Big(z+\frac{z^2}{2}+\dots+\frac{z^p}{p}\Big)\in H(\mathbb C).
$$

\(E_p(1)=0\), \(E_p(0)=1\).
:::

:::thm Lemma 15.8
For every integer \(p\ge0\) and \(|z|\le1\),

$$
|1-E_p(z)|\le|z|^{p+1}.
$$
:::

:::proof
For \(p=0\), \(|1-E_0(z)|=|z|\). Assume \(p\ge1\). Since \(E_p(0)=1\) and \(E_p'(w)=-w^p\exp\big(w+\dots+\frac{w^p}{p}\big)\),

$$
1-E_p(z)=-\int_0^zE_p'(w)\,dw=\int_0^zw^p\exp\Big(w+\frac{w^2}{2}+\dots+\frac{w^p}{p}\Big)dw .
$$

Write \(\exp\big(w+\dots+\frac{w^p}{p}\big)=\sum_{n=0}^\infty a_nw^n\) with \(a_n\ge0\). By uniform convergence,

$$
1-E_p(z)=\sum_{n=0}^\infty a_n\int_0^zw^{n+p}\,dw=\sum_{n=0}^\infty\frac{a_n}{n+p+1}z^{n+p+1}=z^{p+1}\sum_{n=0}^\infty\frac{a_n}{n+p+1}z^n .
$$

Since all coefficients are nonnegative, for \(|z|\le1\),

$$
\frac{|1-E_p(z)|}{|z|^{p+1}}\le\sum_{n=0}^\infty\frac{a_n}{n+p+1}=1-E_p(1)=1.\quad∎
$$
:::

:::thm Theorem 15.9
Let \(z_n\in\mathbb C\setminus\{0\}\) with \(r_n=|z_n|\to\infty\), and let \(\{p_n\}\) be nonnegative integers such that

$$
\sum_{n=1}^\infty\Big(\frac{r}{r_n}\Big)^{p_n+1}<\infty\qquad\forall r>0.
$$

Then \(P(z)=\displaystyle\prod_{n=1}^\infty E_{p_n}\Big(\frac{z}{z_n}\Big)\) is entire, and \(m(P;\alpha)\) is the number of times \(\alpha\) occurs in the sequence \(z_1,z_2,\dots\).
:::

:::note Remark
(1) 그런 \(\{p_n\}\)은 항상 있다. 예: \(p_n=n\).

(2) \(z_n=n\)이면 \(p_n=1\)로 충분하다(\(\sum(r/n)^2<\infty\)).
:::

:::proof
Fix \(r>0\) and choose \(N\) with \(r/r_n<1\) for \(n\ge N\) (\(\because r_n\to\infty\)). For \(|z|\le r\) and \(n\ge N\) we have \(|z/z_n|\le1\), so by Lemma 15.8,

$$
\Big|1-E_{p_n}\Big(\frac{z}{z_n}\Big)\Big|\le\Big|\frac{z}{z_n}\Big|^{p_n+1}\le\Big(\frac{r}{r_n}\Big)^{p_n+1}.
$$

So \(\sum\big|1-E_{p_n}(z/z_n)\big|\) converges uniformly on compact subsets of \(\mathbb C\) (Weierstrass M-test). By Theorem 15.6, the product converges u.o.c.s. of \(\mathbb C\) and has the stated zeros. ∎
:::

:::thm Theorem 15.10 (Weierstrass factorization theorem)
Let \(f\) be entire, \(f\not\equiv0\), \(m=m(f;0)\), and \(z_1,z_2,\dots\) the nonzero zeros of \(f\) (multiplicity만큼 반복해서 적는다). Then there are nonnegative integers \(p_n\) and an entire \(g\) with

$$
f(z)=z^me^{g(z)}\prod_{n=1}^\infty E_{p_n}\Big(\frac{z}{z_n}\Big).
$$

(polynomial이 아닌 임의의 entire function의 factorization.)
:::

:::proof
\(|z_n|\to\infty\) (otherwise \(f\equiv0\)). Choose \(p_n\) so that \(\prod E_{p_n}(z/z_n)\) is entire with zeros exactly at \(z_1,z_2,\dots\). Then

$$
\frac{f(z)}{z^m\prod_{n}E_{p_n}(z/z_n)}
$$

is entire (\(0\) is removable) and zero free on \(\mathbb C\), which is simply connected. So it equals \(e^{g(z)}\) for some entire \(g\). ∎

zero가 유한 개면 product도 finite product이다.
:::

:::note Remark
The factorization is **not unique**.
:::

:::thm A general result
Let \(A\subset\Omega\) have no limit point in \(\Omega\) (so \(A\) is countable), and to each \(\alpha\in A\) assign a positive integer \(m(\alpha)\). Then there is \(f\in H(\Omega)\) with \(Z(f)=A\) and \(m(f;\alpha)=m(\alpha)\) for all \(\alpha\in A\).
:::

:::note
노트에는 증명 없이 결과만 적혀 있다.
:::

:::thm Theorem 15.12
If \(f\) is meromorphic in \(\Omega\), there are \(g,h\in H(\Omega)\) with \(f=g/h\).
:::

:::proof
Let \(A\) be the set of poles of \(f\) in \(\Omega\) and \(m(\alpha)\) the order of the pole at \(\alpha\in A\). By the general result there is \(h\in H(\Omega)\) with \(Z(h)=A\) and \(m(h;\alpha)=m(\alpha)\). Then \(fh\) has only removable singularities, so \(fh\in H(\Omega)\). Let \(g=fh\). ∎
:::
