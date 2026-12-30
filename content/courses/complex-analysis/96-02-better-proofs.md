---
chapter: Review Notes
title: Better Proofs (Chapters 12–15)
---
:::ex Exercise 12.2: the Schwarz–Pick form
:::

:::proof Shorter proof
Transporting Schwarz–Pick from the disc to the upper half plane gives

$$
|f'(z)|\le\frac{1-|f(z)|^2}{2\,\operatorname{Im}z}.
$$

At \(z=i\) this is \(|f'(i)|\le\frac12\), with equality iff \(f(i)=0\) and \(f\) is a conformal map onto the disc. ∎
:::

:::ex Exercise 12.15: one argument instead of three cases
:::

:::proof Shorter proof
Suppose there is no such sequence. Then \(|f(z)|\to\infty\) as \(|z|\to1\). So \(f\) has only finitely many zeros; let \(P\) be the polynomial with these zeros, counted with multiplicity. Then \(h=P/f\) is holomorphic in \(\mathbb D\), and \(h(z)\to0\) as \(|z|\to1\). By the maximum modulus theorem \(h\equiv0\), so \(P\equiv0\): a contradiction. ∎
:::

:::ex Exercise 15.23: two lines with Jensen's formula
:::

:::proof Shorter proof
Apply Jensen's formula to \(g=1-f\), with \(g(0)=1\):

$$
0=\log|g(0)|=\sum_{n=1}^{N}\log|\lambda_n|+\frac{1}{2\pi}\int_{-\pi}^{\pi}\log|1-f(e^{i\theta})|\,d\theta .
$$

Since \(|1-f|\ge2\) on \(\mathbb T\), \(\sum\log|\lambda_n|\le-\log2\), that is, \(|\lambda_1\cdots\lambda_N|\le\frac12\). Equality forces \(|1-f|=2\) on \(\mathbb T\), hence \(f=3\) there, which is impossible. ∎
:::
