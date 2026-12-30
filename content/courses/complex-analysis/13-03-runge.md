---
chapter: Chapter 13. Approximations by Rational Functions
title: 13.3 Runge's Theorem
---
:::note Recall (Thm 6.19, p. 130)
Let \(X\) be a locally compact Hausdorff space. For every bounded linear functional \(\Phi\) on \(C_0(X)\) there is a unique regular complex Borel measure \(\mu\) with

$$
\Phi(f)=\int_Xf\,d\mu\quad(f\in C_0(X)),\qquad\|\Phi\|=|\mu|(X).
$$

So \(C_0(X)^*=M(X)\), the set of complex Borel measures on \(X\). (노트의 "\(M(X)=C_0(X)\)"는 쌍대공간 표시 \({}^*\)가 빠진 것이다.)
:::

:::thm Theorem 13.6 (Runge, simple version)
Let \(K\) be compact in \(\mathbb C\) and \(A\) a set containing one point from each component of \(S^2\setminus K\) (at most countable: \(S^2\setminus K\) is open, a union of countably many disjoint open sets). Let \(f\in H(K)\) (i.e. \(f\in H(\Omega)\) for some open \(\Omega\supset K\)) and \(\varepsilon>0\). Then there is a rational function \(R\) such that

(i) the poles of \(R\) lie in \(A\),

(ii) \(\|f-R\|_K<\varepsilon\) (\(\|\cdot\|_K\)는 \(K\) 위의 sup-norm).
:::

:::proof Hahn–Banach로 바꾸기
Let \(X=C(K)\) with the sup-norm (Banach, \(K\) compact) and \(M\subseteq X\) the linear space of rational functions with poles in \(A\). Goal: \(f\in\bar M\). By the consequence of Hahn–Banach (Thm 5.19), it suffices to show: every \(\Lambda\in X^*\) with \(\Lambda(M)=0\) has \(\Lambda(f)=0\). By Theorem 6.19, this means: if \(\mu\in M(K)\) satisfies

$$
\int_KR\,d\mu=0\qquad\forall R\in M,
$$

then \(\int_Kf\,d\mu=0\).
:::

:::proof Claim 1: \(\int f\,d\mu\)를 \(h\)로 쓰기
Choose an open \(\Omega\supset K\) with \(f\in H(\Omega)\), and by Theorem 13.5 a cycle \(\Gamma\subset\Omega\setminus K\) with

$$
f(z)=\frac{1}{2\pi i}\int_\Gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta\qquad(z\in K).
$$

\(\big|\frac{f(\zeta)}{\zeta-z}\big|\) is bounded on \(K\times\Gamma^*\) (\(|\zeta-z|\ge\operatorname{dist}(\Gamma^*,K)>0\), \(\sup_{\Gamma^*}|f|<\infty\)) and \(|\mu|(K)<\infty\), so by Fubini,

$$
\int_Kf\,d\mu=\frac{1}{2\pi i}\int_\Gamma\Big(\int_K\frac{d\mu(z)}{\zeta-z}\Big)f(\zeta)\,d\zeta=-\frac{1}{2\pi i}\int_\Gamma h(\zeta)f(\zeta)\,d\zeta,
$$

where

$$
h(z)=\int_K\frac{d\mu(w)}{w-z},\qquad z\in S^2\setminus K .
$$

\(h\to0\) as \(z\to\infty\), so \(\infty\) is removable, and \(h\in H(S^2\setminus K)\) by Theorem 10.7.
:::

:::proof Claim 2: \(h\equiv0\) on \(S^2\setminus K\)
Let \(A=\{\alpha_j\}_{j\in J}\), \(V_j\) the component of \(S^2\setminus K\) with \(\alpha_j\in V_j\), and \(D(\alpha_j;r_j)\subset V_j\).

**Case 1: \(\alpha_j\in\mathbb C\).** For \(z\in D(\alpha_j;r_j)\) and \(w\in K\),

$$
\frac{1}{w-z}=\frac{1}{(w-\alpha_j)+(\alpha_j-z)}=\frac{1}{w-\alpha_j}\cdot\frac{1}{1-\frac{z-\alpha_j}{w-\alpha_j}},
$$

where \(\big|\frac{z-\alpha_j}{w-\alpha_j}\big|<1\). So by the geometric series (uniform convergence on \(K\) for fixed \(z\)),

$$
\frac{1}{w-z}=\sum_{n=0}^{\infty}\frac{(z-\alpha_j)^n}{(w-\alpha_j)^{n+1}},
$$

$$
h(z)=\sum_{n=0}^{\infty}(z-\alpha_j)^n\int_K\frac{d\mu(w)}{(w-\alpha_j)^{n+1}}=0,
$$

since each \((w-\alpha_j)^{-(n+1)}\) is a rational function in \(M\). Hence \(h=0\) on \(D(\alpha_j;r_j)\), and by the identity theorem \(h\equiv0\) on \(V_j\).

**Case 2: \(\alpha_j=\infty\).** For \(|z|\) large and \(w\in K\) (bounded),

$$
\frac{1}{w-z}=-\frac1z\cdot\frac{1}{1-\frac wz}=-\sum_{n=0}^{\infty}\frac{w^n}{z^{n+1}} .
$$

The polynomials \(w^n\) are in \(M\), so similarly \(h\equiv0\) on \(D(\infty;r)\subset V_j\), hence on \(V_j\). Therefore \(h\equiv0\) on \(S^2\setminus K\).
:::

:::proof 결론
\(\Gamma^*\subset S^2\setminus K\), so \(h=0\) on \(\Gamma^*\) and \(\int_Kf\,d\mu=0\). By Theorem 5.19, \(f\in\bar M\). ∎
:::

:::thm Corollary 13.7
Let \(K\subset\mathbb C\) be compact with \(S^2\setminus K\) **connected**. For every \(f\in H(K)\) and \(\varepsilon>0\) there is a polynomial \(P\) with \(\|f-P\|_K<\varepsilon\).
:::

:::proof
Take \(A=\{\infty\}\) in Theorem 13.6 (pole을 \(\infty\)에서만 갖는 rational function이 polynomial이다). ∎
:::

:::thm Theorem 13.9 (Runge, general version)
Let \(\Omega\) be open in \(\mathbb C\) and \(A\) a set containing one point from each component of \(S^2\setminus\Omega\) (\(S^2\setminus\Omega\) may have uncountably many components: Cantor set). For every \(f\in H(\Omega)\) there are rational functions \(R_1,R_2,\dots\) such that

(i) the poles of \(R_n\) lie in \(A\),

(ii) \(R_n\to f\) u.o.c.s. of \(\Omega\).
:::

:::proof
Take compact \(K_n\subset\Omega\) as in Lemma 13.3: \(\Omega=\bigcup K_n\), \(K_n\subset\operatorname{Int}K_{n+1}\), every compact subset of \(\Omega\) lies in some \(K_n\), and every component of \(S^2\setminus K_n\) contains a component of \(S^2\setminus\Omega\). By the simple version there is a rational \(R_n\) with poles in \(A\) (by the last property) and

$$
\|R_n-f\|_{K_n}<\frac1n .
$$

Every compact \(K\subset\Omega\) lies in some \(K_n\), so \(R_n\to f\) u.o.c.s. of \(\Omega\). ∎
:::
