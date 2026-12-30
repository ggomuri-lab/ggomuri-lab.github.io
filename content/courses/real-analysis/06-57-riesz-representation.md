---
chapter: Chapter 6. Complex Measures (Rudin)
title: 6.4 The Riesz Representation Theorem
---
:::thm 6.16 Riesz representation
Let \(1\le p<\infty\), \(\mu\) a positive \(\sigma\)-finite measure on \(X\), and \(\Phi\) a bounded linear functional on \(L^p(\mu)\). There is a unique \(g\in L^q(\mu)\), \(\frac1p+\frac1q=1\), with

$$
\Phi(f)=\int_Xfg\,d\mu\qquad(f\in L^p(\mu)).\qquad(*)
$$

Moreover \(\|\Phi\|=\|g\|_q\). So \(L^q(\mu)\) is isometrically isomorphic to \((L^p(\mu))^*\).
:::

:::proof Uniqueness
Let \(g,g'\) both satisfy \((*)\). Taking \(f=\chi_E\) with \(\mu(E)<\infty\) gives \(\int_E(g-g')\,d\mu=0\). By Theorem 1.39, \(g=g'\) a.e. on each set of finite measure, and by \(\sigma\)-finiteness a.e. on \(X\). ∎
:::

:::proof Existence, \(\mu(X)<\infty\): a measure from Φ
\((*)\) and Hölder give \(\|\Phi\|\le\|g\|_q\), so we need the existence of \(g\) and \(\|g\|_q\le\|\Phi\|\). The case \(\Phi=0\) is trivial. Define \(\lambda(E)=\Phi(\chi_E)\). \(\lambda\) is finitely additive. Let \(E=\bigcup E_j\) be a disjoint union and \(A_k=E_1\cup\dots\cup E_k\). Then

$$
\|\chi_E-\chi_{A_k}\|_p=\mu(E\setminus A_k)^{1/p}\to0,
$$

so by the continuity of \(\Phi\), \(\lambda(E)=\lim\lambda(A_k)=\sum_j\lambda(E_j)\). Thus \(\lambda\) is a complex measure. If \(\mu(E)=0\), then \(\|\chi_E\|_p=0\) and \(\lambda(E)=0\). So \(\lambda\ll\mu\), and by Radon–Nikodym there is \(g\in L^1(\mu)\) with

$$
\Phi(\chi_E)=\int_Eg\,d\mu\qquad(E\in\mathfrak M).
$$

By linearity \((*)\) holds for simple \(f\). Every \(f\in L^\infty(\mu)\) is a uniform limit of simple \(f_i\), so \(\|f_i-f\|_p\to0\), and \((*)\) holds for all \(f\in L^\infty(\mu)\).
:::

:::proof \(p=1\)
For every \(E\),

$$
\Big|\int_Eg\,d\mu\Big|=|\Phi(\chi_E)|\le\|\Phi\|\,\mu(E).
$$

By Theorem 1.40, \(|g|\le\|\Phi\|\) a.e. So \(g\in L^\infty(\mu)\) and \(\|g\|_\infty\le\|\Phi\|\).
:::

:::proof \(1<p<\infty\)
There is a measurable \(\alpha\) with \(|\alpha|=1\) and \(\alpha g=|g|\) (Prop. 1.9(e)). Let \(E_n=\{|g|\le n\}\) and \(f=\chi_{E_n}|g|^{q-1}\alpha\). Then \(f\in L^\infty(\mu)\), and \(|f|^p=|g|^q\) on \(E_n\) since \(q=p(q-1)\). Hence

$$
\int_{E_n}|g|^q\,d\mu=\int_Xfg\,d\mu=\Phi(f)\le\|\Phi\|\Big(\int_{E_n}|g|^q\,d\mu\Big)^{1/p}.
$$

Therefore \(\int\chi_{E_n}|g|^q\,d\mu\le\|\Phi\|^q\). Since \(E_n\subset E_{n+1}\), the monotone convergence theorem gives \(\|g\|_q\le\|\Phi\|\).
:::

:::proof Conclusion for \(\mu(X)<\infty\)
Both sides of \((*)\) are continuous on \(L^p(\mu)\) and agree on \(L^\infty(\mu)\), which is dense in \(L^p(\mu)\) for \(p<\infty\). So \((*)\) holds on \(L^p(\mu)\), and \(\|g\|_q=\|\Phi\|\).
:::

:::proof 보충 풀이: \(\mu(X)=\infty\)
Take \(w\) as in Lemma 6.9 and put \(d\tilde\mu=w\,d\mu\), a finite measure. The map \(F\mapsto w^{1/p}F\) is a linear isometry of \(L^p(\tilde\mu)\) onto \(L^p(\mu)\), so \(\Psi(F)=\Phi(w^{1/p}F)\) is a functional on \(L^p(\tilde\mu)\) with \(\|\Psi\|=\|\Phi\|\). By the finite case there is \(G\in L^q(\tilde\mu)\) representing \(\Psi\). Let \(g=w^{1/q}G\) (and \(g=G\) if \(p=1\)). Then \(\|g\|_q=\|G\|_{L^q(\tilde\mu)}=\|\Phi\|\), and

$$
\Phi(f)=\Psi(w^{-1/p}f)=\int_Xw^{-1/p}fG\,w\,d\mu=\int_Xfg\,d\mu.\quad∎
$$
:::

:::note \(p=2\)
For \(p=q=2\), \((L^2(\mu))^*\) is \(L^2(\mu)\) itself: \(\Lambda(f)=\int_Xfg\,d\mu\) is the inner product of \(f\) with \(\bar g\). This is the Riesz representation on a Hilbert space.
:::

:::fix 교정
노트는 \(\mu(X)=\infty\)인 경우를 "If \(\mu(X)=\infty\),"에서 멈췄다. 위의 보충 풀이로 채웠다. 또 \(1<p<\infty\)의 결론 "\(\|g\|_p=\|\Phi\|\)"는 \(\|g\|_q\)이다.
:::
