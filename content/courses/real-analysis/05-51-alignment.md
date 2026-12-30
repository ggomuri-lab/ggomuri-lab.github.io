---
chapter: Chapter 5. Dual Spaces (Luenberger)
title: 5.7 Alignment and Orthogonal Complements
---
:::def Reflexive space
Let \(J: X\to X^{**}\) be the natural map \((Jx)(x^*)=x^*(x)\). \(X\) is **reflexive** if \(J\) is onto, and then we write \(X=X^{**}\).
:::

:::fix 교정
노트는 \(X=(X^*)^*\)라고만 적었다. 단순히 어떤 isometric isomorphism이 있는 것으로는 부족하고(James space가 반례), natural map \(J\)가 onto여야 한다.
:::

:::note Examples
Every Hilbert space is reflexive. Infinite dimensional \(L^1\) and \(\ell^1\) are not reflexive. For \(1<p<\infty\), \(L^p\) and \(\ell^p\) are reflexive, with

$$
(\ell^p)^*=\ell^q,\qquad(L^p)^*=L^q,\qquad\frac1p+\frac1q=1 .
$$
:::

:::def Aligned and orthogonal vectors
\(x^*\in X^*\) is **aligned** with \(x\in X\) if \(\langle x^*,x\rangle=\|x^*\|\,\|x\|\), like two parallel vectors: \(v\cdot w=\|v\|\,\|w\|\) when the angle between them is \(0\).

\(x\in X\) and \(x^*\in X^*\) are **orthogonal** if \(\langle x^*,x\rangle=0\). This \(\langle\cdot,\cdot\rangle\) is a pairing, not an inner product.
:::

:::def Orthogonal complements
For \(S\subset X\), the **orthogonal complement** \(S^{\perp}\) consists of all \(x^*\in X^*\) orthogonal to every \(x\in S\). For \(U\subset X^*\), the orthogonal complement of \(U\) in \(X\), written \({}^{\perp}U\), consists of all \(x\in X\) orthogonal to every \(x^*\in U\).
:::

:::thm Double complement (p. 118)
If \(M\) is a closed subspace of a normed space \(X\), then \({}^{\perp}(M^{\perp})=M\).
:::

:::proof 보충 풀이
\(M\subset{}^{\perp}(M^{\perp})\) is clear from the definitions. If \(x_0\notin M=\bar M\), Theorem 5.19 gives \(f\in M^{\perp}\) with \(f(x_0)\ne0\), so \(x_0\notin{}^{\perp}(M^{\perp})\). ∎
:::
