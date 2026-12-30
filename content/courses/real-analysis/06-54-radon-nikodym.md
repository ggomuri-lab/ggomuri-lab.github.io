---
chapter: Chapter 6. Complex Measures (Rudin)
title: 6.3 The Lebesgue–Radon–Nikodym Theorem
---
:::thm 6.10 Lebesgue–Radon–Nikodym
Let \(\mu\) be a positive \(\sigma\)-finite measure and \(\lambda\) a complex measure on \(\mathfrak M\).

1. (a) (Lebesgue decomposition) There is a unique pair of complex measures \(\lambda_a,\lambda_s\) with \(\lambda=\lambda_a+\lambda_s\), \(\lambda_a\ll\mu\), \(\lambda_s\perp\mu\). If \(\lambda\) is positive and finite, so are \(\lambda_a,\lambda_s\).
2. (b) (Radon–Nikodym) There is a unique \(h\in L^1(\mu)\) with \(\lambda_a(E)=\int_Eh\,d\mu\) for all \(E\in\mathfrak M\).

\(h\) is the **Radon–Nikodym derivative**, written \(h=d\lambda_a/d\mu\).
:::

:::proof Step 1. a functional on \(L^2(\varphi)\)
Let first \(\lambda\) be positive and bounded. Take \(w\) as in Lemma 6.9 and put \(d\varphi=d\lambda+w\,d\mu\), that is, \(\varphi(E)=\lambda(E)+\int_Ew\,d\mu\). Then \(\varphi\) is a positive bounded measure, and

$$
\int_Xf\,d\varphi=\int_Xf\,d\lambda+\int_Xfw\,d\mu
$$

holds for indicators, hence for simple functions, hence for all nonnegative measurable \(f\). Since \(\lambda\le\varphi\), the Schwarz inequality gives for \(f\in L^2(\varphi)\)

$$
\Big|\int_Xf\,d\lambda\Big|\le\int_X|f|\,d\lambda\le\int_X|f|\,d\varphi\le\Big(\int_X|f|^2d\varphi\Big)^{1/2}\varphi(X)^{1/2}.
$$

So \(f\mapsto\int f\,d\lambda\) is a bounded linear functional on the Hilbert space \(L^2(\varphi)\). Hence there is \(g\in L^2(\varphi)\) with

$$
\int_Xf\,d\lambda=\int_Xfg\,d\varphi\qquad(f\in L^2(\varphi)).\qquad(*)
$$
:::

:::proof Step 2. \(0\le g\le1\)
Put \(f=\chi_E\) with \(\varphi(E)>0\). Since \(0\le\lambda\le\varphi\),

$$
0\le\frac{1}{\varphi(E)}\int_Eg\,d\varphi=\frac{\lambda(E)}{\varphi(E)}\le1.
$$

By Theorem 1.40 (if all averages of an \(L^1\) function lie in a closed set \(S\), its values lie in \(S\) a.e.), \(g(x)\in[0,1]\) a.e. We may assume \(0\le g\le1\) everywhere. Then \((*)\) reads

$$
\int_X(1-g)f\,d\lambda=\int_Xfgw\,d\mu.\qquad(**)
$$
:::

:::proof Step 3. the decomposition
Let \(A=\{0\le g<1\}\), \(B=\{g=1\}\), and \(\lambda_a(E)=\lambda(A\cap E)\), \(\lambda_s(E)=\lambda(B\cap E)\). With \(f=\chi_B\) in \((**)\) we get \(\int_Bw\,d\mu=0\). Since \(w>0\), \(\mu(B)=0\). As \(\lambda_s\) is concentrated on \(B\), \(\lambda_s\perp\mu\).
:::

:::proof Step 4. the density
Since \(g\) is bounded, \((**)\) holds for \(f=(1+g+\dots+g^n)\chi_E\):

$$
\int_E(1-g^{n+1})\,d\lambda=\int_Eg(1+g+\dots+g^n)\,w\,d\mu.
$$

On \(B\), \(1-g^{n+1}=0\). On \(A\), \(g^{n+1}\downarrow0\). So the left side increases to \(\lambda(A\cap E)=\lambda_a(E)\). On the right the integrands increase a.e. \([\mu]\) to

$$
h=\frac{gw}{1-g}
$$

(because \(\mu(B)=0\)). By the monotone convergence theorem,

$$
\lambda_a(E)=\int_Eh\,d\mu\qquad(E\in\mathfrak M).
$$

With \(E=X\), \(h\in L^1(\mu)\). So \(\mu(E)=0\) implies \(\lambda_a(E)=0\), that is, \(\lambda_a\ll\mu\).
:::

:::proof Step 5. complex λ and uniqueness
Write \(\lambda=\lambda_1+i\lambda_2\) with real \(\lambda_j=\lambda_j^+-\lambda_j^-\), and apply the above to the four positive measures.

If \(\lambda_a+\lambda_s=\lambda_a'+\lambda_s'\), then \(\lambda_a-\lambda_a'=\lambda_s'-\lambda_s\) is both \(\ll\mu\) and \(\perp\mu\), so it is \(0\) by Proposition 6.8(g). And \(\int_Eh\,d\mu=\int_Eh'\,d\mu\) for all \(E\) gives \(h=h'\) a.e. ∎
:::

:::fix 교정
노트는 Step 4에서 "\(B\)의 점에서 \(1-g^{n+1}=1\)"이라고 적고 좌변의 극한을 \(\lambda(E)=\lambda(E\cap A)\)로 썼다. \(B\)에서는 \(g=1\)이므로 \(1-g^{n+1}=0\)이고, 극한은 \(\lambda(E\cap A)\)이다. 그 밖에 "\(\lambda_a\in L^1(\mu)\)"는 \(h\in L^1(\mu)\)이고, "\(\mu(E)<0\)"은 \(\mu(E)=0\)이다. 유일성 증명은 노트에 없어 덧붙였다.
:::
