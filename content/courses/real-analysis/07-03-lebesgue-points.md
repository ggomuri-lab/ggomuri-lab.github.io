---
chapter: Chapter 7. Differentiation
title: 7.2 Lebesgue Points
---
:::def 7.6 Lebesgue point
Let \(f\in L^1(\mathbb R^k)\). A point \(x\in\mathbb R^k\) at which

$$
\lim_{r\to0}\frac{1}{m(B_r)}\int_{B(x,r)}|f(y)-f(x)|\,dm(y)=0\qquad(*)
$$

is a **Lebesgue point** of \(f\): the averages of \(|f-f(x)|\) are small on small balls centered at \(x\). \((*)\) holds if \(f\) is continuous at \(x\), so every point of continuity is a Lebesgue point.
:::

:::thm 7.7
If \(f\in L^1(\mathbb R^k)\), almost every \(x\in\mathbb R^k\) is a Lebesgue point of \(f\).
:::

:::thm 7.8
Let \(\mu\) be a complex Borel measure on \(\mathbb R^k\) with \(\mu\ll m\) and \(f=d\mu/dm\). Then \(D\mu=f\) a.e. \([m]\), and

$$
\mu(E)=\int_E(D\mu)\,dm
$$

for every Borel set \(E\).
:::

:::proof 보충 풀이
At a Lebesgue point \(x\) of \(f\),

$$
\Big|\frac{\mu(B(x,r))}{m(B_r)}-f(x)\Big|\le\frac{1}{m(B_r)}\int_{B(x,r)}|f-f(x)|\,dm\to0 .
$$

By Theorem 7.7 this is so a.e. The second formula is then the Radon–Nikodym theorem. ∎
:::

So, roughly, the symmetric derivative \(D\mu\) is the Radon–Nikodym derivative: \(d\mu/dm\) can also be obtained as a limit of the quotients \(Q_r\mu\).

:::def 7.9 Shrinking nicely
Let \(x\in\mathbb R^k\). Borel sets \(\{E_i\}\) **shrink to \(x\) nicely** if there is \(\alpha>0\) and balls \(B(x,r_i)\) with \(r_i\downarrow0\) such that

$$
E_i\subset B(x,r_i),\qquad m(E_i)\ge\alpha\,m(B(x,r_i))\qquad(i=1,2,3,\dots).
$$
:::

:::ex
If \(m(E_i)=1/i^2\) and \(m(B(x,r_i))=1/i\), then \(m(E_i)/m(B(x,r_i))=1/i\to0\), so \(E_i\) does not shrink to \(x\) nicely.
:::

:::thm 7.10
For each \(x\in\mathbb R^k\) let \(\{E_i(x)\}\) shrink to \(x\) nicely, and let \(f\in L^1(\mathbb R^k)\). Then

$$
f(x)=\lim_{i\to\infty}\frac{1}{m(E_i(x))}\int_{E_i(x)}f\,dm
$$

at every Lebesgue point of \(f\), hence a.e. \([m]\).
:::

:::proof
Let \(x\) be a Lebesgue point and \(\alpha(x),r_i\) as in 7.9. Since \(\alpha(x)\,m(B(x,r_i))\le m(E_i(x))\) and \(E_i(x)\subset B(x,r_i)\),

$$
\frac{\alpha(x)}{m(E_i(x))}\int_{E_i(x)}|f-f(x)|\,dm\le\frac{1}{m(B(x,r_i))}\int_{B(x,r_i)}|f-f(x)|\,dm\to0 .
$$

Since \(\alpha(x)>0\), the averages of \(f\) over \(E_i(x)\) tend to \(f(x)\). ∎
:::
