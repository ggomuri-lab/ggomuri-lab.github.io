---
chapter: Chapter 7. Differentiation
title: 7.2 Differentiation of Integrals and of Measures
---
:::thm 7.11
If \(f\in L^1(\mathbb R)\) and \(F(x)=\int_{-\infty}^{x}f\,dm\), then \(F'(x)=f(x)\) a.e. \([m]\).
:::

:::proof
Let \(x\) be a Lebesgue point of \(f\), \(\delta_i>0\), \(\delta_i\to0\), and \(E_i=[x,x+\delta_i]\subset B(x,2\delta_i)\). \(\{E_i\}\) shrinks to \(x\) nicely, so by Theorem 7.10

$$
f(x)=\lim_{i\to\infty}\frac{1}{m(E_i)}\int_x^{x+\delta_i}f\,dm=\lim_{i\to\infty}\frac{F(x+\delta_i)-F(x)}{\delta_i}.
$$

So the right-hand derivative of \(F\) at \(x\) is \(f(x)\). With \(E_i=[x-\delta_i,x]\) the left-hand derivative is \(f(x)\) too. ∎
:::

:::thm 7.13
For each \(x\in\mathbb R^k\) let \(\{E_i(x)\}\) shrink to \(x\) nicely, and let \(\mu\) be a complex Borel measure with \(\mu\perp m\). Then

$$
\lim_{i\to\infty}\frac{\mu(E_i(x))}{m(E_i(x))}=0\qquad\text{a.e. }[m].
$$
:::

:::thm 7.14
Let \(\{E_i(x)\}\) shrink to \(x\) nicely for each \(x\), and let \(d\mu=f\,dm+d\mu_s\) be the Lebesgue decomposition of a complex Borel measure \(\mu\) with respect to \(m\). Then

$$
\lim_{i\to\infty}\frac{\mu(E_i(x))}{m(E_i(x))}=f(x)\qquad\text{a.e. }[m].
$$

In particular \(\mu\perp m\) iff \((D\mu)(x)=0\) a.e. \([m]\).
:::

:::proof
Since \(\mu_s\perp m\), by Theorems 7.13 and 7.10, a.e. \([m]\),

$$
\lim_{i\to\infty}\frac{\mu(E_i(x))}{m(E_i(x))}=\lim_{i\to\infty}\frac{1}{m(E_i(x))}\Big(\int_{E_i(x)}f\,dm+\mu_s(E_i(x))\Big)=f(x).\quad∎
$$
:::
