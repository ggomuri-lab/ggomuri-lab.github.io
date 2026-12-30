:::thm 9.11 Inversion theorem
\(f\in L^1\), \(\hat f\in L^1\)이고

$$
g(x)=\int_{-\infty}^{\infty}\hat f(t)\,e^{itx}\,dm(t)\qquad(x\in\mathbb R),
$$

이면 \(g\in C_0\)이고 a.e. \(f=g\)이다.
:::

:::proof 보충 풀이
\(g(x)\)는 \(\hat f\)의 Fourier transform의 \(-x\)에서의 값이므로 Theorem 9.6에 의해 \(g\in C_0\)이다. Proposition 9.8에 의해

$$
(f*h_\lambda)(x)=\int H(\lambda t)\,\hat f(t)\,e^{ixt}\,dm(t).
$$

\(\hat f\in L^1\)이므로 LDCT에 의해 \(\lambda\to0\)일 때 우변은 모든 \(x\)에서 \(g(x)\)로 간다. Theorem 9.10에 의해 \(L^1\)에서 \(f*h_\lambda\to f\)이므로 어떤 subsequence가 a.e.에서 \(f\)로 수렴한다. 따라서 a.e. \(f=g\). ∎
:::

:::thm 9.12 Uniqueness theorem
\(f\in L^1\)이고 모든 \(t\in\mathbb R\)에서 \(\hat f(t)=0\)이면 a.e. \(f=0\)이다.
:::

:::proof 보충 풀이
\(\hat f=0\in L^1\)이므로 inversion theorem에 의해 a.e. \(f(x)=\int0\,dm=0\)이다. ∎
:::

:::fix 교정
노트의 \(g(x)=\int\hat f(t)e^{itx}\,dt\)는 9.1의 measure를 쓰는 \(dm(t)\)이다.
:::
