---
chapter: Chapter 6. Compact Operators (Brezis)
title: 6.1 Compact Operators and the Adjoint
---
This chapter follows Brezis, Functional Analysis, Sobolev Spaces and PDE: compact operators and the spectral decomposition of self-adjoint compact operators.

:::note Review: finite dimension
To solve \(Ax=b\) for a linear \(A: V\to W\) with \(\dim V<\infty\), we use the rank–nullity theorem

$$
\dim R(A)+\dim N(A)=\dim V,
$$

with \(R(A)\) the range and \(N(A)\) the kernel. If \(\dim V=\dim W\), then \(A\) is surjective iff it is injective \((N(A)=\{0\})\). So an injective or surjective \(A\) is invertible and \(x=A^{-1}b\). This holds only in finite dimension. In infinite dimension the substitute is Fredholm theory for compact operators.
:::

:::fix 교정
노트에는 \(\dim V=\dim W\)가 없다. 이 조건이 없으면 surjective와 injective는 동치가 아니다. 또 injective의 조건은 \(\ker A=\emptyset\)이 아니라 \(\ker A=\{0\}\)이다.
:::

Unless stated otherwise, \(E,F\) are Banach spaces.

:::def Adjoint
The transpose \(A^T\) of a matrix becomes in infinite dimension the adjoint of a bounded operator. For a bounded linear \(T: E\to F\), the **adjoint** \(T^*: F^*\to E^*\) is defined by

$$
\langle T^*y,x\rangle=\langle y,Tx\rangle\qquad(x\in E,\ y\in F^*).
$$
:::

:::note
For matrices, \((x,A^Ty)=(y,Ax)\) in the inner product: the transpose is exactly this.
:::

:::def Compact operator
Let \(\mathcal L(E,F)\) be the set of bounded operators from \(E\) to \(F\) and \(B_E=\{x\in E: \|x\|\le1\}\). \(T\in\mathcal L(E,F)\) is **compact** if \(T(B_E)\) has compact closure in \(F\) in the strong (norm) topology, where \(x_n\to x\) means \(\|x_n-x\|_F\to0\). The set of compact operators is \(\mathcal K(E,F)\), and \(\mathcal K(E)=\mathcal K(E,E)\).
:::

:::thm 6.1
\(\mathcal K(E,F)\) is a closed subspace of \(\mathcal L(E,F)\).
:::

:::def Finite rank
\(T\in\mathcal L(E,F)\) has **finite rank** if its range \(R(T)\) is finite dimensional.
:::

:::thm Corollary 6.2
If \(T_n\) are finite rank operators, \(T\in\mathcal L(E,F)\) and \(\|T_n-T\|_{\mathcal L(E,F)}\to0\), then \(T\in\mathcal K(E,F)\).
:::

:::note
Matrices (finite dimension) sit inside compact operators, which sit inside the bounded linear operators on an infinite dimensional space.
:::

:::fix 교정
노트는 6.2의 "converse is also true"라고 적었다. 일반 Banach space에서는 거짓이다(Enflo의 반례: approximation property가 없는 공간). \(F\)가 Hilbert space이면 참이다.
:::
