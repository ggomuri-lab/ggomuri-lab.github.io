---
chapter: Chapter 6. Compact Operators (Brezis)
title: 6.2 The Fredholm Alternative
---
:::thm 6.6 Fredholm alternative
Let \(T\in\mathcal K(E)\). Then

1. (a) \(N(I-T)\) is finite dimensional,
2. (b) \(R(I-T)\) is closed,
3. (c) \(N(I-T)=\{0\}\) iff \(R(I-T)=E\),
4. (d) \(\dim N(I-T)=\dim N(I-T^*)\).

(c) generalizes the rank–nullity theorem. By (b), \(R(I-T)\) is a closed subspace of a Banach space, hence itself a Banach space.
:::

:::note Facts used
**Corollary 2.18** (p. 45), for a bounded linear \(A: E\to F\): \(N(A)={}^{\perp}R(A^*)\), \(N(A^*)=R(A)^{\perp}\), \(N(A)^{\perp}\supset\overline{R(A^*)}\), \({}^{\perp}N(A^*)=\overline{R(A)}\).

**Theorem 6.4** (Schauder): \(T\in\mathcal K(E,F)\) iff \(T^*\in\mathcal K(F^*,E^*)\).
:::

:::proof 보충 풀이: (a) and (b)
(a) On \(N(I-T)\) we have \(x=Tx\), so the unit ball of \(N(I-T)\) lies in \(\overline{T(B_E)}\) and is compact. By Theorem 6.5 the space is finite dimensional.

(b) Let \(u_n-Tu_n\to f\). Put \(d_n=\operatorname{dist}(u_n,N(I-T))\). Since \(N(I-T)\) is finite dimensional, there is \(v_n\in N(I-T)\) with \(\|u_n-v_n\|=d_n\). Note that \((u_n-v_n)-T(u_n-v_n)\to f\). If \(d_n\to\infty\) along a subsequence, then \(w_n=(u_n-v_n)/d_n\) satisfies \(w_n-Tw_n\to0\) and, by compactness, \(Tw_n\to z\) along a subsequence. So \(w_n\to z\) with \(z\in N(I-T)\), contrary to \(\operatorname{dist}(w_n,N(I-T))=1\). Hence \(d_n\) is bounded, \(T(u_n-v_n)\to h\) along a subsequence, and \(u_n-v_n\to f+h=:g\). Then \(g-Tg=f\). ∎
:::

:::proof (c) ⇒: setting
Let \(N(I-T)=\{0\}\) and suppose \(E_1=R(I-T)\ne E\). Let \(E_2=(I-T)E_1\).

\(E_1\) is a Banach space, being a closed subspace of \(E\): a Cauchy sequence in \(E_1\) converges in \(E\), and the limit lies in \(E_1\).

\(T(E_1)\subset E_1\): for \(x\in E_1\), \(Tx=x-(I-T)x\in E_1\).

\(T|_{E_1}\in\mathcal K(E_1)\): \(\overline{T(B_{E_1})}\) is compact in \(E\) and contained in the closed set \(E_1\).

\(E_2\subset E_1\) is closed, by (b) applied to \(T|_{E_1}\).

\(E_2\ne E_1\): take \(x\in E\setminus E_1\). Then \((I-T)x\in E_1\). If \((I-T)x=(I-T)x'\) with \(x'\in E_1\), injectivity gives \(x=x'\in E_1\), which is false. So \((I-T)x\in E_1\setminus E_2\).
:::

:::fix 교정
노트에서 \(E_2\)가 closed subspace라는 부분은 비어 있어 (b)로 채웠다. \(E_2\ne E_1\)의 논증(\(Tx_1\in E_1\), \(Tx_2\in E\setminus E_1\))은 성립하지 않아 위의 injectivity 논증으로 바꿨다.
:::

:::proof (c) ⇒: a descending chain
Put \(E_n=(I-T)^n(E)\). Repeating the step above, \(\{E_n\}\) is a strictly descending chain of closed subspaces. By Riesz's lemma there are \(u_n\in E_n\) with \(\|u_n\|=1\) and \(\operatorname{dist}(u_n,E_{n+1})\ge\frac12\). Now

$$
Tu_n-Tu_m=\big[u_n-(u_n-Tu_n)+(u_m-Tu_m)\big]-u_m .
$$

If \(n>m\), then \(E_{n+1}\subset E_n\subset E_{m+1}\subset E_m\), so the bracket lies in \(E_{m+1}\). Hence

$$
\|Tu_n-Tu_m\|\ge\operatorname{dist}(u_m,E_{m+1})\ge\tfrac12 .
$$

So \(\{Tu_n\}\) has no convergent subsequence, which is impossible for a compact \(T\). Therefore \(R(I-T)=E\).
:::

:::proof (c) ⇐
Let \(R(I-T)=E\). By Corollary 2.18,

$$
N(I-T^*)=R(I-T)^{\perp}=\{0\}.
$$

\(T^*\) is compact, so the direction (⇒) gives \(R(I-T^*)=E^*\). By Corollary 2.18 again,

$$
N(I-T)={}^{\perp}R(I-T^*)=\{0\}.\quad∎
$$
:::

(d) is proved in Brezis, Theorem 6.6; the note states it without proof.

:::note Solving equations
In finite dimension, to solve \(Ax=b\) it is enough that \(A\) is injective or surjective. In infinite dimension the Fredholm alternative concerns the solvability of \((I-T)u=f\):

- either for every \(f\in E\) the equation \((I-T)u=f\) has a unique solution (when \(N(I-T)=\{0\}\)),
- or the homogeneous equation \((I-T)u=0\) has \(n\) linearly independent solutions, and then the inhomogeneous equation is solvable iff \(f\in{}^{\perp}N(I-T^*)\).

By (d) this is a condition of finitely many steps.
:::
