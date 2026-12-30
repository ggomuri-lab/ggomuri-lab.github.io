---
chapter: Chapter 13. Approximations by Rational Functions
title: 13.1 The Riemann Sphere and Singularities at Infinity
---
:::def Riemann sphere

$$
S^2=\mathbb C\cup\{\infty\}.
$$

Its topology makes it homeomorphic to the unit sphere in \(\mathbb R^3\).
:::

infinity의 punctured neighborhood는 \(\mathbb C\) 안의 (disc 바깥 모양의) bounded가 아닌 open set이다. \(D'(\infty;R)=\{z\in\mathbb C:|z|>R\}\).

:::def Isolated singularity at \(\infty\)
If \(f\in H(D'(\infty;R))\), then \(f\) has an isolated singularity at \(\infty\). It is

1. **removable** iff \(f(1/z)\) has a removable singularity at \(0\) (\(f(1/z)\) is holomorphic in a deleted neighborhood of \(0\)) \(\iff\lim_{z\to0}z\,f(1/z)=0\),
2. a **pole** (of order \(k\)) iff \(f(1/z)\) has a pole (of order \(k\)) at \(0\),
3. an **essential singularity** iff \(f(1/z)\) has an essential singularity at \(0\).
:::

:::fix 교정
노트의 1번에는 \(\lim_{z\to0}f(1/z)=0\)으로 적혀 있다. Riemann theorem의 조건은 \(\lim_{z\to0}z\,f(1/z)=0\)이다(constant function \(1\)도 \(\infty\)에서 제거 가능).
:::

:::note Note
- \(f\) has a removable singularity at \(\infty\iff f\) is bounded in a deleted neighborhood of \(\infty\) (Riemann) \(\iff\displaystyle\lim_{z\to\infty}\frac{f(z)}{z}=0\).
- Every nonconstant polynomial has a pole at \(\infty\) (of order \(k\) = degree): in \(a_0+a_1z+\dots+a_kz^k\), the part \(a_1z+\dots+a_kz^k\) is the principal part.
- Every non-polynomial entire function has an essential singularity at \(\infty\) (\(\infty\)에서 principal part가 무한히 많다).
:::

:::def Rational functions
\(Q/P\) with polynomials \(Q,P\), \(P\) nonconstant, has the **partial fractions decomposition**

$$
\frac{Q(z)}{P(z)}=A_0(z)+\sum_{j=1}^{k}A_j\Big(\frac{1}{z-a_j}\Big),
$$

where \(A_0,\dots,A_k\) are polynomials, \(A_1,\dots,A_k\) have no constant term, and \(a_1,\dots,a_k\) are the distinct zeros of \(P\).
:::

:::fix 교정
노트는 \(\sum A_j/(z-a_j)\)라고 쓰고 \(a_j\)를 "\(Q\)의 zero"이라 했다. multiple root가 있으면 \(1/(z-a_j)\)의 polynomial이 필요하고, \(a_j\)는 denominator \(P\)의 zero다.
:::

:::thm Lemma 13.3
Let \(\Omega\) be an open set in \(\mathbb C\) (not necessarily connected). There are compact sets \(K_1,K_2,\dots\) in \(\Omega\) such that

(i) \(\Omega=\bigcup_{n=1}^\infty K_n\),

(ii) \(K_n\subset\operatorname{Int}(K_{n+1})\),

(iii) every compact subset of \(\Omega\) is contained in some \(K_n\),

(iv) every component of \(S^2\setminus K_n\) contains a component of \(S^2\setminus\Omega\).
:::

:::proof sketch
Let (distance in the **spherical metric**, spherical metric)

$$
K_n=\{z\in\Omega:\operatorname{dist}(z,S^2\setminus\Omega)\ge\tfrac1n\}=\Big(\bigcup_{a\in S^2\setminus\Omega}(\tfrac1n\text{-neighborhood of }a)\Big)^c .
$$

직관적으로 (iv)는 "\(K_n\) 안에 (\(\Omega\)에 없던) 구멍이 생기지 않는다"는 뜻이다. 그런 구멍이 있다면 그 구멍은 \(S^2\setminus\Omega\)의 component를 품지 못한다.
:::

:::fix 교정
노트의 정의는 \(\operatorname{dist}(z,\partial\Omega)<1/n\)으로 되어 있다. boundary에서 \(1/n\) **이상** 떨어진 점을 모아야 \(K_n\)이 compact이고 커진다. 바로 다음 줄의 complement 표현이 그 뜻이다.
:::
