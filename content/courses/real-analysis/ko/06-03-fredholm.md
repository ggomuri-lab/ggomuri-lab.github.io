:::thm 6.6 Fredholm alternative
\(T\in\mathcal K(E)\)라 하자. 그러면

1. (a) \(N(I-T)\)는 finite dimensional이다.
2. (b) \(R(I-T)\)는 closed이다.
3. (c) \(N(I-T)=\{0\}\)일 필요충분조건은 \(R(I-T)=E\)이다.
4. (d) \(\dim N(I-T)=\dim N(I-T^*)\).

(c)는 rank–nullity theorem의 일반화이다. (b)에 의해 \(R(I-T)\)는 Banach space의 closed subspace이므로 그 자체로 Banach space이다.
:::

:::note Facts used
**Corollary 2.18** (p. 45), bounded linear \(A: E\to F\)에 대해: \(N(A)={}^{\perp}R(A^*)\), \(N(A^*)=R(A)^{\perp}\), \(N(A)^{\perp}\supset\overline{R(A^*)}\), \({}^{\perp}N(A^*)=\overline{R(A)}\).

**Theorem 6.4** (Schauder): \(T\in\mathcal K(E,F)\)일 필요충분조건은 \(T^*\in\mathcal K(F^*,E^*)\)이다.
:::

:::proof 보충 풀이: (a) and (b)
(a) \(N(I-T)\)에서 \(x=Tx\)이므로 \(N(I-T)\)의 unit ball은 \(\overline{T(B_E)}\)에 포함되어 compact이다. Theorem 6.5에 의해 이 공간은 finite dimensional이다.

(b) \(u_n-Tu_n\to f\)라 하자. \(d_n=\operatorname{dist}(u_n,N(I-T))\)로 둔다. \(N(I-T)\)가 finite dimensional이므로 \(\|u_n-v_n\|=d_n\)인 \(v_n\in N(I-T)\)가 있다. \((u_n-v_n)-T(u_n-v_n)\to f\)임에 주의한다. 어떤 subsequence에서 \(d_n\to\infty\)이면 \(w_n=(u_n-v_n)/d_n\)은 \(w_n-Tw_n\to0\)을 만족하고, compactness에 의해 subsequence를 따라 \(Tw_n\to z\)이다. 따라서 \(w_n\to z\), \(z\in N(I-T)\)가 되어 \(\operatorname{dist}(w_n,N(I-T))=1\)에 모순이다. 그러므로 \(d_n\)은 bounded이고, subsequence를 따라 \(T(u_n-v_n)\to h\), \(u_n-v_n\to f+h=:g\)이다. 그러면 \(g-Tg=f\)이다. ∎
:::

:::proof (c) ⇒: setting
\(N(I-T)=\{0\}\)이고 \(E_1=R(I-T)\ne E\)라 하자. \(E_2=(I-T)E_1\)로 둔다.

\(E_1\)은 \(E\)의 closed subspace이므로 Banach space이다: \(E_1\)의 Cauchy sequence는 \(E\)에서 수렴하고 그 극한은 \(E_1\)에 속한다.

\(T(E_1)\subset E_1\): \(x\in E_1\)이면 \(Tx=x-(I-T)x\in E_1\).

\(T|_{E_1}\in\mathcal K(E_1)\): \(\overline{T(B_{E_1})}\)는 \(E\)에서 compact이고 closed set \(E_1\)에 포함된다.

\(E_2\subset E_1\)은 closed이다((b)를 \(T|_{E_1}\)에 적용).

\(E_2\ne E_1\): \(x\in E\setminus E_1\)을 택하면 \((I-T)x\in E_1\)이다. \(x'\in E_1\)에 대해 \((I-T)x=(I-T)x'\)이면 injectivity에 의해 \(x=x'\in E_1\)이 되어 거짓이다. 따라서 \((I-T)x\in E_1\setminus E_2\).
:::

:::fix 교정
노트에서 \(E_2\)가 closed subspace라는 부분은 비어 있어 (b)로 채웠다. \(E_2\ne E_1\)의 논증(\(Tx_1\in E_1\), \(Tx_2\in E\setminus E_1\))은 성립하지 않아 위의 injectivity 논증으로 바꿨다.
:::

:::proof (c) ⇒: a descending chain
\(E_n=(I-T)^n(E)\)라 하자. 위의 단계를 반복하면 \(\{E_n\}\)은 closed subspace의 strictly descending chain이다. Riesz's lemma에 의해 \(\|u_n\|=1\), \(\operatorname{dist}(u_n,E_{n+1})\ge\frac12\)인 \(u_n\in E_n\)이 있다. 이제

$$
Tu_n-Tu_m=\big[u_n-(u_n-Tu_n)+(u_m-Tu_m)\big]-u_m .
$$

\(n>m\)이면 \(E_{n+1}\subset E_n\subset E_{m+1}\subset E_m\)이므로 괄호 안은 \(E_{m+1}\)에 속한다. 따라서

$$
\|Tu_n-Tu_m\|\ge\operatorname{dist}(u_m,E_{m+1})\ge\tfrac12 .
$$

즉 \(\{Tu_n\}\)은 convergent subsequence가 없는데, compact \(T\)에서는 불가능하다. 그러므로 \(R(I-T)=E\).
:::

:::proof (c) ⇐
\(R(I-T)=E\)라 하자. Corollary 2.18에 의해

$$
N(I-T^*)=R(I-T)^{\perp}=\{0\}.
$$

\(T^*\)는 compact이므로 (⇒) 방향에서 \(R(I-T^*)=E^*\)이다. 다시 Corollary 2.18에 의해

$$
N(I-T)={}^{\perp}R(I-T^*)=\{0\}.\quad∎
$$
:::

(d)의 증명은 Brezis, Theorem 6.6에 있다. 노트는 증명 없이 적었다.

:::note Solving equations
finite dimension에서 \(Ax=b\)를 풀려면 \(A\)가 injective 또는 surjective이면 충분하다. infinite dimension에서 Fredholm alternative는 \((I-T)u=f\)의 solvability에 관한 것이다.

- 모든 \(f\in E\)에 대해 \((I-T)u=f\)가 유일한 해를 갖거나 (\(N(I-T)=\{0\}\)일 때),
- homogeneous equation \((I-T)u=0\)이 \(n\)개의 linearly independent 해를 갖고, 이때 inhomogeneous equation이 풀릴 필요충분조건은 \(f\in{}^{\perp}N(I-T^*)\)이다.

(d)에 의해 이는 유한 번의 확인으로 끝나는 조건이다.
:::
