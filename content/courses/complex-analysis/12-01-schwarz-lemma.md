---
chapter: Chapter 12. The Maximum Modulus Principle
title: 12.1 The Schwarz Lemma
---
:::thm Theorem 12.2 (Schwarz lemma)
Suppose \(f\in H^\infty\), \(f: \mathbb D\to\mathbb C\), \(\|f\|_\infty\le1\), and \(f(0)=0\). Then

(1) \(|f(z)|\le|z|\) for all \(z\in\mathbb D\),

(2) \(|f'(0)|\le1\).

Equality in (1) at some \(z\ne0\), or equality in (2), holds iff \(f(z)=\lambda z\) for some \(\lambda\in\mathbb T\) (rotation).
:::

:::proof
Since \(f(0)=0\), \(f(z)/z\) has a removable singularity at \(0\). So there is \(g\in H(\mathbb D)\) with \(f(z)=zg(z)\). For \(0<r<1\) and \(z\in D(0;r)\), by the maximum modulus theorem,

$$
|g(z)|\le\max_\theta\frac{|f(re^{i\theta})|}{r}\le\frac1r\qquad(\because\ \|f\|_\infty\le1).
$$

Letting \(r\to1\), \(|g(z)|\le1\) for all \(z\in\mathbb D\), i.e. \(|f(z)|\le|z|\). Since

$$
f'(0)=\lim_{z\to0}\frac{f(z)-f(0)}{z-0}=\lim_{z\to0}\frac{f(z)}{z}=g(0),
$$

\(|f'(0)|\le1\).

If \(|g(z)|=1\) for some \(z\in\mathbb D\), then \(g\) is constant by the maximum modulus theorem, so \(f(z)=\lambda z\) with \(\lambda\in\mathbb T\). The converse is clear. ∎
:::
