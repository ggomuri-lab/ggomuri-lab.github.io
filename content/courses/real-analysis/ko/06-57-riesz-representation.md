:::thm 6.16 Riesz representation
\(1\le p<\infty\), \(\mu\)는 \(X\) 위의 positive \(\sigma\)-finite measure, \(\Phi\)는 \(L^p(\mu)\)의 bounded linear functional이라 하자. 다음을 만족하는 \(g\in L^q(\mu)\) (\(\frac1p+\frac1q=1\))가 유일하게 있다.

$$
\Phi(f)=\int_Xfg\,d\mu\qquad(f\in L^p(\mu)).\qquad(*)
$$

또한 \(\|\Phi\|=\|g\|_q\)이다. 즉 \(L^q(\mu)\)는 \((L^p(\mu))^*\)와 isometrically isomorphic하다.
:::

:::proof Uniqueness
\(g,g'\)가 모두 \((*)\)를 만족한다고 하자. \(\mu(E)<\infty\)인 \(f=\chi_E\)를 넣으면 \(\int_E(g-g')\,d\mu=0\)이다. Theorem 1.39에 의해 finite measure set마다 a.e. \(g=g'\)이고, \(\sigma\)-finiteness에 의해 \(X\)에서 a.e. 같다. ∎
:::

:::proof Existence, \(\mu(X)<\infty\): a measure from Φ
\((*)\)와 Hölder에서 \(\|\Phi\|\le\|g\|_q\)이므로, \(g\)의 존재와 \(\|g\|_q\le\|\Phi\|\)를 보이면 된다. \(\Phi=0\)은 자명하다. \(\lambda(E)=\Phi(\chi_E)\)로 정의하면 \(\lambda\)는 finitely additive이다. \(E=\bigcup E_j\)를 disjoint union, \(A_k=E_1\cup\dots\cup E_k\)라 하면

$$
\|\chi_E-\chi_{A_k}\|_p=\mu(E\setminus A_k)^{1/p}\to0,
$$

이므로 \(\Phi\)의 continuity에 의해 \(\lambda(E)=\lim\lambda(A_k)=\sum_j\lambda(E_j)\)이다. 즉 \(\lambda\)는 complex measure이다. \(\mu(E)=0\)이면 \(\|\chi_E\|_p=0\)이고 \(\lambda(E)=0\)이다. 따라서 \(\lambda\ll\mu\)이고, Radon–Nikodym에 의해 다음을 만족하는 \(g\in L^1(\mu)\)가 있다.

$$
\Phi(\chi_E)=\int_Eg\,d\mu\qquad(E\in\mathfrak M).
$$

linearity에 의해 \((*)\)는 simple \(f\)에서 성립한다. 모든 \(f\in L^\infty(\mu)\)는 simple \(f_i\)의 uniform limit이므로 \(\|f_i-f\|_p\to0\)이고, \((*)\)는 모든 \(f\in L^\infty(\mu)\)에서 성립한다.
:::

:::proof \(p=1\)
모든 \(E\)에 대해

$$
\Big|\int_Eg\,d\mu\Big|=|\Phi(\chi_E)|\le\|\Phi\|\,\mu(E).
$$

Theorem 1.40에 의해 a.e. \(|g|\le\|\Phi\|\)이다. 따라서 \(g\in L^\infty(\mu)\), \(\|g\|_\infty\le\|\Phi\|\).
:::

:::proof \(1<p<\infty\)
\(|\alpha|=1\), \(\alpha g=|g|\)인 measurable \(\alpha\)가 있다(Prop. 1.9(e)). \(E_n=\{|g|\le n\}\), \(f=\chi_{E_n}|g|^{q-1}\alpha\)라 하자. 그러면 \(f\in L^\infty(\mu)\)이고, \(q=p(q-1)\)이므로 \(E_n\)에서 \(|f|^p=|g|^q\)이다. 따라서

$$
\int_{E_n}|g|^q\,d\mu=\int_Xfg\,d\mu=\Phi(f)\le\|\Phi\|\Big(\int_{E_n}|g|^q\,d\mu\Big)^{1/p}.
$$

그러므로 \(\int\chi_{E_n}|g|^q\,d\mu\le\|\Phi\|^q\)이다. \(E_n\subset E_{n+1}\)이므로 monotone convergence theorem에 의해 \(\|g\|_q\le\|\Phi\|\).
:::

:::proof Conclusion for \(\mu(X)<\infty\)
\((*)\)의 양변은 \(L^p(\mu)\)에서 continuous이고 \(L^\infty(\mu)\)에서 같으며, \(p<\infty\)이면 \(L^\infty(\mu)\)는 \(L^p(\mu)\)에서 dense이다. 따라서 \((*)\)는 \(L^p(\mu)\)에서 성립하고 \(\|g\|_q=\|\Phi\|\)이다.
:::

:::proof 보충 풀이: \(\mu(X)=\infty\)
Lemma 6.9의 \(w\)를 택하고 finite measure \(d\tilde\mu=w\,d\mu\)를 둔다. \(F\mapsto w^{1/p}F\)는 \(L^p(\tilde\mu)\)에서 \(L^p(\mu)\) 위로의 linear isometry이므로, \(\Psi(F)=\Phi(w^{1/p}F)\)는 \(\|\Psi\|=\|\Phi\|\)인 \(L^p(\tilde\mu)\)의 functional이다. finite 경우에 의해 \(\Psi\)를 표현하는 \(G\in L^q(\tilde\mu)\)가 있다. \(g=w^{1/q}G\) (\(p=1\)이면 \(g=G\))로 두면 \(\|g\|_q=\|G\|_{L^q(\tilde\mu)}=\|\Phi\|\)이고

$$
\Phi(f)=\Psi(w^{-1/p}f)=\int_Xw^{-1/p}fG\,w\,d\mu=\int_Xfg\,d\mu.\quad∎
$$
:::

:::note \(p=2\)
\(p=q=2\)이면 \((L^2(\mu))^*\)는 \(L^2(\mu)\) 자신이다: \(\Lambda(f)=\int_Xfg\,d\mu\)는 \(f\)와 \(\bar g\)의 inner product이다. 이것이 Hilbert space의 Riesz representation이다.
:::

:::fix 교정
노트는 \(\mu(X)=\infty\)인 경우를 "If \(\mu(X)=\infty\),"에서 멈췄다. 위의 보충 풀이로 채웠다. 또 \(1<p<\infty\)의 결론 "\(\|g\|_p=\|\Phi\|\)"는 \(\|g\|_q\)이다.
:::
