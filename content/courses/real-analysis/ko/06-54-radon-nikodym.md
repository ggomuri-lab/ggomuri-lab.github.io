:::thm 6.10 Lebesgue–Radon–Nikodym
\(\mu\)를 \(\mathfrak M\) 위의 positive \(\sigma\)-finite measure, \(\lambda\)를 complex measure라 하자.

1. (a) (Lebesgue decomposition) \(\lambda=\lambda_a+\lambda_s\), \(\lambda_a\ll\mu\), \(\lambda_s\perp\mu\)인 complex measure의 쌍 \(\lambda_a,\lambda_s\)가 유일하게 있다. \(\lambda\)가 positive이고 finite이면 \(\lambda_a,\lambda_s\)도 그렇다.
2. (b) (Radon–Nikodym) 모든 \(E\in\mathfrak M\)에서 \(\lambda_a(E)=\int_Eh\,d\mu\)인 \(h\in L^1(\mu)\)가 유일하게 있다.

\(h\)를 **Radon–Nikodym derivative**라 하고 \(h=d\lambda_a/d\mu\)로 쓴다.
:::

:::proof Step 1. a functional on \(L^2(\varphi)\)
먼저 \(\lambda\)가 positive이고 bounded라 하자. Lemma 6.9의 \(w\)를 택하고 \(d\varphi=d\lambda+w\,d\mu\), 즉 \(\varphi(E)=\lambda(E)+\int_Ew\,d\mu\)로 둔다. 그러면 \(\varphi\)는 positive bounded measure이고

$$
\int_Xf\,d\varphi=\int_Xf\,d\lambda+\int_Xfw\,d\mu
$$

는 indicator에서, 따라서 simple function에서, 따라서 모든 nonnegative measurable \(f\)에서 성립한다. \(\lambda\le\varphi\)이므로 Schwarz inequality에 의해 \(f\in L^2(\varphi)\)에 대해

$$
\Big|\int_Xf\,d\lambda\Big|\le\int_X|f|\,d\lambda\le\int_X|f|\,d\varphi\le\Big(\int_X|f|^2d\varphi\Big)^{1/2}\varphi(X)^{1/2}.
$$

즉 \(f\mapsto\int f\,d\lambda\)는 Hilbert space \(L^2(\varphi)\)의 bounded linear functional이다. 따라서 다음을 만족하는 \(g\in L^2(\varphi)\)가 있다.

$$
\int_Xf\,d\lambda=\int_Xfg\,d\varphi\qquad(f\in L^2(\varphi)).\qquad(*)
$$
:::

:::proof Step 2. \(0\le g\le1\)
\(\varphi(E)>0\)인 \(f=\chi_E\)를 넣는다. \(0\le\lambda\le\varphi\)이므로

$$
0\le\frac{1}{\varphi(E)}\int_Eg\,d\varphi=\frac{\lambda(E)}{\varphi(E)}\le1.
$$

Theorem 1.40(\(L^1\) 함수의 모든 평균이 closed set \(S\)에 있으면 함숫값이 a.e. \(S\)에 있다)에 의해 a.e. \(g(x)\in[0,1]\)이다. 모든 점에서 \(0\le g\le1\)이라 해도 된다. 그러면 \((*)\)는

$$
\int_X(1-g)f\,d\lambda=\int_Xfgw\,d\mu.\qquad(**)
$$
:::

:::proof Step 3. the decomposition
\(A=\{0\le g<1\}\), \(B=\{g=1\}\), \(\lambda_a(E)=\lambda(A\cap E)\), \(\lambda_s(E)=\lambda(B\cap E)\)라 하자. \((**)\)에 \(f=\chi_B\)를 넣으면 \(\int_Bw\,d\mu=0\)이다. \(w>0\)이므로 \(\mu(B)=0\)이다. \(\lambda_s\)는 \(B\)에 concentrated되므로 \(\lambda_s\perp\mu\).
:::

:::proof Step 4. the density
\(g\)가 bounded이므로 \((**)\)는 \(f=(1+g+\dots+g^n)\chi_E\)에서 성립한다.

$$
\int_E(1-g^{n+1})\,d\lambda=\int_Eg(1+g+\dots+g^n)\,w\,d\mu.
$$

\(B\)에서 \(1-g^{n+1}=0\)이고 \(A\)에서 \(g^{n+1}\downarrow0\)이다. 따라서 좌변은 \(\lambda(A\cap E)=\lambda_a(E)\)로 증가한다. 우변의 integrand는 a.e. \([\mu]\)로 다음으로 증가한다.

$$
h=\frac{gw}{1-g}
$$

(\(\mu(B)=0\)이므로). monotone convergence theorem에 의해

$$
\lambda_a(E)=\int_Eh\,d\mu\qquad(E\in\mathfrak M).
$$

\(E=X\)로 두면 \(h\in L^1(\mu)\)이다. 따라서 \(\mu(E)=0\)이면 \(\lambda_a(E)=0\), 즉 \(\lambda_a\ll\mu\).
:::

:::proof Step 5. complex λ and uniqueness
\(\lambda=\lambda_1+i\lambda_2\), real \(\lambda_j=\lambda_j^+-\lambda_j^-\)로 쓰고 네 개의 positive measure에 위 결과를 적용한다.

\(\lambda_a+\lambda_s=\lambda_a'+\lambda_s'\)이면 \(\lambda_a-\lambda_a'=\lambda_s'-\lambda_s\)는 \(\ll\mu\)이면서 \(\perp\mu\)이므로 Proposition 6.8(g)에 의해 \(0\)이다. 또 모든 \(E\)에서 \(\int_Eh\,d\mu=\int_Eh'\,d\mu\)이면 a.e. \(h=h'\)이다. ∎
:::

:::fix 교정
노트는 Step 4에서 "\(B\)의 점에서 \(1-g^{n+1}=1\)"이라고 적고 좌변의 극한을 \(\lambda(E)=\lambda(E\cap A)\)로 썼다. \(B\)에서는 \(g=1\)이므로 \(1-g^{n+1}=0\)이고, 극한은 \(\lambda(E\cap A)\)이다. 그 밖에 "\(\lambda_a\in L^1(\mu)\)"는 \(h\in L^1(\mu)\)이고, "\(\mu(E)<0\)"은 \(\mu(E)=0\)이다. 유일성 증명은 노트에 없어 덧붙였다.
:::
