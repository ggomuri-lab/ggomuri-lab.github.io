이 장은 Brezis, Functional Analysis, Sobolev Spaces and PDE를 따른다: compact operator와 self-adjoint compact operator의 spectral decomposition.

:::note Review: finite dimension
\(\dim V<\infty\)인 linear \(A: V\to W\)에 대해 \(Ax=b\)를 풀 때는 rank–nullity theorem을 쓴다.

$$
\dim R(A)+\dim N(A)=\dim V,
$$

여기서 \(R(A)\)는 range, \(N(A)\)는 kernel이다. \(\dim V=\dim W\)이면 \(A\)가 surjective일 필요충분조건은 injective \((N(A)=\{0\})\)인 것이다. 따라서 injective나 surjective인 \(A\)는 invertible이고 \(x=A^{-1}b\)이다. 이는 finite dimension에서만 성립한다. infinite dimension에서는 compact operator의 Fredholm theory가 그 역할을 한다.
:::

:::fix 교정
노트에는 \(\dim V=\dim W\)가 없다. 이 조건이 없으면 surjective와 injective는 동치가 아니다. 또 injective의 조건은 \(\ker A=\emptyset\)이 아니라 \(\ker A=\{0\}\)이다.
:::

따로 말하지 않으면 \(E,F\)는 Banach space이다.

:::def Adjoint
행렬의 transpose \(A^T\)는 infinite dimension에서 bounded operator의 adjoint가 된다. bounded linear \(T: E\to F\)의 **adjoint** \(T^*: F^*\to E^*\)는 다음으로 정의한다.

$$
\langle T^*y,x\rangle=\langle y,Tx\rangle\qquad(x\in E,\ y\in F^*).
$$
:::

:::note
행렬에서는 inner product로 \((x,A^Ty)=(y,Ax)\)이다: transpose가 바로 이것이다.
:::

:::def Compact operator
\(\mathcal L(E,F)\)를 \(E\)에서 \(F\)로의 bounded operator 집합, \(B_E=\{x\in E: \|x\|\le1\}\)라 하자. \(T(B_E)\)의 closure가 \(F\)의 strong (norm) topology에서 compact이면 \(T\in\mathcal L(E,F)\)는 **compact**이다. 여기서 \(x_n\to x\)는 \(\|x_n-x\|_F\to0\)을 뜻한다. compact operator의 집합을 \(\mathcal K(E,F)\)로 쓰고 \(\mathcal K(E)=\mathcal K(E,E)\)이다.
:::

:::thm 6.1
\(\mathcal K(E,F)\)는 \(\mathcal L(E,F)\)의 closed subspace이다.
:::

:::def Finite rank
range \(R(T)\)가 finite dimensional이면 \(T\in\mathcal L(E,F)\)는 **finite rank**이다.
:::

:::thm Corollary 6.2
\(T_n\)이 finite rank operator, \(T\in\mathcal L(E,F)\), \(\|T_n-T\|_{\mathcal L(E,F)}\to0\)이면 \(T\in\mathcal K(E,F)\)이다.
:::

:::note
행렬(finite dimension)은 compact operator에 속하고, compact operator는 infinite dimensional space의 bounded linear operator에 속한다.
:::

:::fix 교정
노트는 6.2의 "converse is also true"라고 적었다. 일반 Banach space에서는 거짓이다(Enflo의 반례: approximation property가 없는 공간). \(F\)가 Hilbert space이면 참이다.
:::
