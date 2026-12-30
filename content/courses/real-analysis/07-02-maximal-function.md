---
chapter: Chapter 7. Differentiation
title: 7.1 The Covering Lemma and the Maximal Theorem
---
:::note Recall (RCA, Chapter 2, p. 50)
For a \(k\)-cell \(W=\{x\in\mathbb R^k: \alpha_i<\xi_i<\beta_i\}\) let \(\operatorname{vol}(W)=\prod_{i=1}^{k}(\beta_i-\alpha_i)\). Lebesgue measure \(m=m_k\) satisfies \(m(W)=\operatorname{vol}(W)\) (Theorem 2.20).
:::

:::thm Lemma 7.3
If \(W=\bigcup_{i=1}^{N}B(x_i,r_i)\), there is \(S\subset\{1,\dots,N\}\) such that

1. (a) the balls \(B(x_i,r_i)\), \(i\in S\), are disjoint,
2. (b) \(W\subset\bigcup_{i\in S}B(x_i,3r_i)\),
3. (c) \(m(W)\le3^k\sum_{i\in S}m(B(x_i,r_i))\).
:::

:::proof (a) the selection
Order the balls \(B_i=B(x_i,r_i)\) so that \(r_1\ge r_2\ge\dots\ge r_N\). Put \(i_1=1\) and discard all \(B_j\) with \(j>i_1\) which intersect \(B_{i_1}\). Let \(B_{i_2}\) be the first of the remaining balls, and discard all \(B_j\) with \(j>i_2\) which intersect \(B_{i_2}\). Continue as long as possible. After finitely many steps this gives \(S=\{i_1,i_2,\dots\}\).
:::

:::proof (b), (c)
(b) Every discarded \(B_j\) intersects some \(B_i\), \(i\in S\), with \(r_j\le r_i\). Let \(y\in B_j\) and \(z\in B_j\cap B_i\). Then

$$
|y-x_i|\le|y-x_j|+|x_j-z|+|z-x_i|<r_j+r_j+r_i\le3r_i,
$$

so \(B_j\subset B(x_i,3r_i)\).

(c) Since \(m(B(x,3r))=3^km(B(x,r))\),

$$
m(W)\le\sum_{i\in S}m(B(x_i,3r_i))=3^k\sum_{i\in S}m(B(x_i,r_i)).\quad∎
$$
:::

:::thm 7.4 Hardy–Littlewood maximal theorem
If \(\mu\) is a complex Borel measure on \(\mathbb R^k\) and \(\lambda>0\), then

$$
m(\{M\mu>\lambda\})\le3^k\lambda^{-1}\|\mu\|,
$$

where \(\|\mu\|=|\mu|(\mathbb R^k)\).
:::

:::proof
Let \(K\) be a compact subset of the open set \(\{M\mu>\lambda\}\). Each \(x\in K\) is the center of an open ball \(B\) with \(|\mu|(B)>\lambda\,m(B)\). Finitely many of these balls cover \(K\), and by Lemma 7.3 there is a disjoint subcollection \(\{B_1,\dots,B_n\}\) with

$$
m(K)\le3^k\sum_{i=1}^{n}m(B_i)\le3^k\lambda^{-1}\sum_{i=1}^{n}|\mu|(B_i)\le3^k\lambda^{-1}\|\mu\|.
$$

Taking the supremum over \(K\) gives the theorem. ∎
:::

Roughly, the maximal function of a measure cannot be large on a large set: \(m(\{M\mu>\lambda\})\to0\) as \(\lambda\to\infty\).

:::fix 교정
노트는 \(\lambda\)를 "positive measure"라고 적었는데 양수이다. Lemma 7.3 (c)의 \(m(W)=\sum m(B_i)\)는 \(\le\)이다.
:::

:::def 7.5 Weak L¹
If \(f\in L^1(\mathbb R^k)\) and \(\lambda>0\), then

$$
m(\{|f|>\lambda\})\le\lambda^{-1}\|f\|_1,
$$

because \(\lambda\chi_A\le|f|\chi_A\) for \(A=\{|f|>\lambda\}\). A measurable \(f\) for which \(\lambda\,m(\{|f|>\lambda\})\) is a bounded function of \(\lambda>0\) is said to belong to **weak \(L^1\)**.
:::

:::def The maximal function of f
For \(f\in L^1(\mathbb R^k)\) define \(Mf:\mathbb R^k\to[0,\infty]\) by

$$
(Mf)(x)=\sup_{0<r<\infty}\frac{1}{m(B_r)}\int_{B(x,r)}|f|\,dm,
$$

where \(B_r=B(x,r)\) (written when the center does not matter). If \(f\) is identified with the measure \(d\mu=f\,dm\), this agrees with \(M\mu\). So by Theorem 7.4,

$$
m(\{Mf>\lambda\})\le3^k\lambda^{-1}\|f\|_1\qquad(\lambda>0).
$$
:::

:::fix 교정
노트의 마지막 부등식은 \(3^{-k}\)로 적혀 있는데 \(3^k\)이다.
:::
