:::def Reflexive space
\(J: X\to X^{**}\)를 natural map \((Jx)(x^*)=x^*(x)\)라 하자. \(J\)가 onto이면 \(X\)는 **reflexive**이고 \(X=X^{**}\)로 쓴다.
:::

:::fix 교정
노트는 \(X=(X^*)^*\)라고만 적었다. 단순히 어떤 isometric isomorphism이 있는 것으로는 부족하고(James space가 반례), natural map \(J\)가 onto여야 한다.
:::

:::note Examples
모든 Hilbert space는 reflexive이다. infinite dimensional \(L^1\)과 \(\ell^1\)은 reflexive가 아니다. \(1<p<\infty\)에서 \(L^p\)와 \(\ell^p\)는 reflexive이고

$$
(\ell^p)^*=\ell^q,\qquad(L^p)^*=L^q,\qquad\frac1p+\frac1q=1 .
$$
:::

:::def Aligned and orthogonal vectors
\(\langle x^*,x\rangle=\|x^*\|\,\|x\|\)이면 \(x^*\in X^*\)는 \(x\in X\)에 **aligned**되었다고 한다. 평행한 두 vector와 같다: 두 vector의 각이 \(0\)이면 \(v\cdot w=\|v\|\,\|w\|\)이다.

\(\langle x^*,x\rangle=0\)이면 \(x\in X\)와 \(x^*\in X^*\)는 **orthogonal**이다. 여기서 \(\langle\cdot,\cdot\rangle\)는 inner product가 아니라 pairing이다.
:::

:::def Orthogonal complements
\(S\subset X\)의 **orthogonal complement** \(S^{\perp}\)는 모든 \(x\in S\)와 orthogonal인 \(x^*\in X^*\) 전체이다. \(U\subset X^*\)의 \(X\)에서의 orthogonal complement \({}^{\perp}U\)는 모든 \(x^*\in U\)와 orthogonal인 \(x\in X\) 전체이다.
:::

:::thm Double complement (p. 118)
\(M\)이 normed space \(X\)의 closed subspace이면 \({}^{\perp}(M^{\perp})=M\)이다.
:::

:::proof 보충 풀이
\(M\subset{}^{\perp}(M^{\perp})\)는 정의에서 분명하다. \(x_0\notin M=\bar M\)이면 Theorem 5.19에 의해 \(f(x_0)\ne0\)인 \(f\in M^{\perp}\)가 있으므로 \(x_0\notin{}^{\perp}(M^{\perp})\)이다. ∎
:::
