:::note Recall (Thm 6.19, p. 130)
\(X\)를 locally compact Hausdorff space라 하자. \(C_0(X)\) 위의 모든 bounded linear functional \(\Phi\)에 대해 다음을 만족하는 regular complex Borel measure \(\mu\)가 유일하게 있다.

$$
\Phi(f)=\int_Xf\,d\mu\quad(f\in C_0(X)),\qquad\|\Phi\|=|\mu|(X).
$$

따라서 \(C_0(X)^*=M(X)\) (\(X\) 위의 complex Borel measure의 모임)이다. (노트의 "\(M(X)=C_0(X)\)"는 쌍대공간 표시 \({}^*\)가 빠진 것이다.)
:::

:::thm Theorem 13.6 (Runge, simple version)
\(K\)를 \(\mathbb C\)의 compact set, \(A\)를 \(S^2\setminus K\)의 각 component에서 한 점씩 뽑은 set이라 하자 (at most countable: \(S^2\setminus K\)는 open이고 countably many disjoint open set의 합). \(f\in H(K)\) (즉 어떤 open \(\Omega\supset K\)에서 \(f\in H(\Omega)\)), \(\varepsilon>0\)라 하자. 그러면 다음을 만족하는 rational function \(R\)이 있다.

(i) \(R\)의 pole은 \(A\) 안에 있다,

(ii) \(\|f-R\|_K<\varepsilon\) (\(\|\cdot\|_K\)는 \(K\) 위의 sup-norm).
:::

:::proof Hahn–Banach로 바꾸기
\(X=C(K)\) (sup-norm, \(K\) compact이므로 Banach), \(M\subseteq X\)를 pole이 \(A\)에 있는 rational function의 linear space라 하자. 목표: \(f\in\bar M\). Hahn–Banach의 결과 (Thm 5.19)에 의해 \(\Lambda(M)=0\)인 모든 \(\Lambda\in X^*\)가 \(\Lambda(f)=0\)임을 보이면 충분하다. Theorem 6.19에 의해 이는 다음을 뜻한다: \(\mu\in M(K)\)가

$$
\int_KR\,d\mu=0\qquad\forall R\in M,
$$

를 만족하면 \(\int_Kf\,d\mu=0\)이다.
:::

:::proof Claim 1: \(\int f\,d\mu\)를 \(h\)로 쓰기
\(f\in H(\Omega)\)인 open \(\Omega\supset K\)를 택하고, Theorem 13.5에 의해 다음이 성립하는 cycle \(\Gamma\subset\Omega\setminus K\)를 택한다.

$$
f(z)=\frac{1}{2\pi i}\int_\Gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta\qquad(z\in K).
$$

\(\big|\frac{f(\zeta)}{\zeta-z}\big|\)는 \(K\times\Gamma^*\)에서 bounded (\(|\zeta-z|\ge\operatorname{dist}(\Gamma^*,K)>0\), \(\sup_{\Gamma^*}|f|<\infty\))이고 \(|\mu|(K)<\infty\)이므로 Fubini에 의해

$$
\int_Kf\,d\mu=\frac{1}{2\pi i}\int_\Gamma\Big(\int_K\frac{d\mu(z)}{\zeta-z}\Big)f(\zeta)\,d\zeta=-\frac{1}{2\pi i}\int_\Gamma h(\zeta)f(\zeta)\,d\zeta,
$$

여기서

$$
h(z)=\int_K\frac{d\mu(w)}{w-z},\qquad z\in S^2\setminus K .
$$

\(z\to\infty\)일 때 \(h\to0\)이므로 \(\infty\)는 removable이고, Theorem 10.7에 의해 \(h\in H(S^2\setminus K)\)이다.
:::

:::proof Claim 2: \(S^2\setminus K\)에서 \(h\equiv0\)
\(A=\{\alpha_j\}_{j\in J}\), \(V_j\)를 \(\alpha_j\in V_j\)인 \(S^2\setminus K\)의 component, \(D(\alpha_j;r_j)\subset V_j\)라 하자.

**Case 1: \(\alpha_j\in\mathbb C\).** \(z\in D(\alpha_j;r_j)\), \(w\in K\)에 대해

$$
\frac{1}{w-z}=\frac{1}{(w-\alpha_j)+(\alpha_j-z)}=\frac{1}{w-\alpha_j}\cdot\frac{1}{1-\frac{z-\alpha_j}{w-\alpha_j}},
$$

여기서 \(\big|\frac{z-\alpha_j}{w-\alpha_j}\big|<1\)이다. geometric series에 의해 (고정한 \(z\)에 대해 \(K\)에서 uniform convergence)

$$
\frac{1}{w-z}=\sum_{n=0}^{\infty}\frac{(z-\alpha_j)^n}{(w-\alpha_j)^{n+1}},
$$

$$
h(z)=\sum_{n=0}^{\infty}(z-\alpha_j)^n\int_K\frac{d\mu(w)}{(w-\alpha_j)^{n+1}}=0,
$$

각 \((w-\alpha_j)^{-(n+1)}\)은 \(M\)의 rational function이기 때문이다. 따라서 \(D(\alpha_j;r_j)\)에서 \(h=0\)이고, identity theorem에 의해 \(V_j\)에서 \(h\equiv0\)이다.

**Case 2: \(\alpha_j=\infty\).** \(|z|\)가 크고 \(w\in K\) (bounded)이면

$$
\frac{1}{w-z}=-\frac1z\cdot\frac{1}{1-\frac wz}=-\sum_{n=0}^{\infty}\frac{w^n}{z^{n+1}} .
$$

polynomial \(w^n\)은 \(M\)에 속하므로 마찬가지로 \(D(\infty;r)\subset V_j\)에서, 따라서 \(V_j\)에서 \(h\equiv0\)이다. 그러므로 \(S^2\setminus K\)에서 \(h\equiv0\)이다.
:::

:::proof 결론
\(\Gamma^*\subset S^2\setminus K\)이므로 \(\Gamma^*\)에서 \(h=0\)이고 \(\int_Kf\,d\mu=0\)이다. Theorem 5.19에 의해 \(f\in\bar M\)이다. ∎
:::

:::thm Corollary 13.7
\(K\subset\mathbb C\)가 compact이고 \(S^2\setminus K\)가 **connected**라 하자. 모든 \(f\in H(K)\), \(\varepsilon>0\)에 대해 \(\|f-P\|_K<\varepsilon\)인 polynomial \(P\)가 있다.
:::

:::proof
Theorem 13.6에서 \(A=\{\infty\}\)로 둔다 (pole을 \(\infty\)에서만 갖는 rational function이 polynomial이다). ∎
:::

:::thm Theorem 13.9 (Runge, general version)
\(\Omega\)를 \(\mathbb C\)의 open set, \(A\)를 \(S^2\setminus\Omega\)의 각 component에서 한 점씩 뽑은 set이라 하자 (\(S^2\setminus\Omega\)의 component는 uncountable일 수 있다: Cantor set). 모든 \(f\in H(\Omega)\)에 대해 다음을 만족하는 rational function \(R_1,R_2,\dots\)가 있다.

(i) \(R_n\)의 pole은 \(A\) 안에 있다,

(ii) \(\Omega\)에서 \(R_n\to f\) u.o.c.s.
:::

:::proof
Lemma 13.3과 같이 compact \(K_n\subset\Omega\)를 잡는다: \(\Omega=\bigcup K_n\), \(K_n\subset\operatorname{Int}K_{n+1}\), \(\Omega\)의 모든 compact subset은 어떤 \(K_n\)에 들어가고, \(S^2\setminus K_n\)의 모든 component는 \(S^2\setminus\Omega\)의 component를 포함한다. simple version에 의해 pole이 \(A\)에 있고 (마지막 성질에 의해)

$$
\|R_n-f\|_{K_n}<\frac1n .
$$

인 rational \(R_n\)이 있다. \(\Omega\)의 모든 compact \(K\)는 어떤 \(K_n\)에 들어가므로 \(\Omega\)에서 \(R_n\to f\) u.o.c.s.이다. ∎
:::
