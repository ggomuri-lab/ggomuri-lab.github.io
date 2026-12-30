---
chapter: Chapter 6. Compact Operators (Brezis)
title: 6.3 The Spectrum of a Compact Operator
---
The spectrum plays the role of the set of eigenvalues.

:::def Resolvent set and spectrum
Let \(T\in\mathcal L(E)\). The **resolvent set** is

$$
\rho(T)=\{\lambda\in\mathbb R: \ T-\lambda I\text{ is bijective from }E\text{ to }E\},
$$

and the **spectrum** is \(\sigma(T)=\mathbb R\setminus\rho(T)\). A real number \(\lambda\) is an **eigenvalue** if \(N(T-\lambda I)\ne\{0\}\); \(N(T-\lambda I)\) is the **eigenspace**. The set of eigenvalues is \(EV(T)\) (or \(\sigma_p(T)\), the point spectrum).
:::

:::fix 교정
노트는 eigenvalue를 \(N(I-\lambda T)\ne\{0\}\)로 적었는데 \(N(T-\lambda I)\)이다.
:::

:::thm Proposition 6.7
The spectrum \(\sigma(T)\) of a bounded operator is compact and \(\sigma(T)\subset[-\|T\|,\|T\|]\).
:::

:::proof 보충 풀이
If \(|\lambda|>\|T\|\), the series \(\sum_{n\ge0}(T/\lambda)^n\) converges in \(\mathcal L(E)\) and gives the inverse of \(I-T/\lambda\), so \(\lambda\in\rho(T)\). The set \(\rho(T)\) is open: if \(T-\lambda_0I\) is bijective, then \(T-\lambda I=(T-\lambda_0I)\big(I-(\lambda-\lambda_0)(T-\lambda_0I)^{-1}\big)\), and the second factor is invertible for \(\lambda\) near \(\lambda_0\) by the same series. So \(\sigma(T)\) is closed and bounded. ∎
:::

:::fix 교정
노트가 든 이유 "\(\|Tx\|\le\|T\|\) for \(\|x\|=1\)"은 eigenvalue가 \([-\|T\|,\|T\|]\)에 있다는 것만 보인다. spectrum 전체에는 위의 Neumann series가 필요하다.
:::

:::thm 6.8
Let \(T\in\mathcal K(E)\) with \(\dim E=\infty\). Then

1. (a) \(0\in\sigma(T)\),
2. (b) \(\sigma(T)\setminus\{0\}=EV(T)\setminus\{0\}\),
3. (c) one of the following holds: \(\sigma(T)=\{0\}\); or \(\sigma(T)\setminus\{0\}\) is a finite set; or \(\sigma(T)\setminus\{0\}\) is a sequence converging to \(0\).
:::

:::proof (a)
Suppose \(0\notin\sigma(T)\). Then \(T\) is bijective and \(T^{-1}\) is bounded by the open mapping theorem. A composition of a compact operator with a bounded one is compact (Prop. 6.3), so \(I=T\circ T^{-1}\) is compact. Then \(B_E\) is compact, and \(\dim E<\infty\) by Theorem 6.5: a contradiction. ∎
:::

:::fix 교정
노트는 중간에 "\(T^{-1}\)가 compact"임을 보이려 했는데, 그 open cover 논증은 성립하지 않고 필요하지도 않다. \(T\)가 compact이고 \(T^{-1}\)가 bounded인 것으로 충분하다.
:::

:::proof (b)
Let \(\lambda\in\sigma(T)\setminus\{0\}\) and suppose \(N(T-\lambda I)=\{0\}\). By the Fredholm alternative 6.6(c), applied to \(I-T/\lambda\), \(R(T-\lambda I)=E\). So \(T-\lambda I\) is bijective and \(\lambda\in\rho(T)\): a contradiction. Thus every nonzero point of the spectrum of a compact operator is an eigenvalue. ∎
:::

:::thm Lemma 6.2
Let \(T\in\mathcal K(E)\) and \(\lambda_n\in\sigma(T)\setminus\{0\}\) \((n\ge1)\) distinct real numbers with \(\lambda_n\to\lambda\). Then \(\lambda=0\).
:::

:::proof Lemma 6.2: a strictly increasing chain
By (b) there are \(e_n\ne0\) with \(Te_n=\lambda_ne_n\). Let \(E_n=\operatorname{span}\{e_1,\dots,e_n\}\). The \(e_n\) are linearly independent: suppose this holds up to \(n\) and \(e_{n+1}=\sum_{i\le n}\alpha_ie_i\). Then

$$
Te_{n+1}=\sum_{i\le n}\alpha_i\lambda_ie_i=\sum_{i\le n}\alpha_i\lambda_{n+1}e_i,
$$

so \(\sum\alpha_i(\lambda_i-\lambda_{n+1})e_i=0\), hence every \(\alpha_i=0\), contrary to \(e_{n+1}\ne0\). So \(E_n\subsetneq E_{n+1}\). Also \((T-\lambda_nI)E_n\subset E_{n-1}\).
:::

:::proof Lemma 6.2: conclusion
By Riesz's lemma there are \(u_n\in E_n\), \(\|u_n\|=1\), with \(\operatorname{dist}(u_n,E_{n-1})\ge\frac12\). For \(2\le m<n\), \(E_m\subset E_{n-1}\) and

$$
\frac{Tu_n}{\lambda_n}-\frac{Tu_m}{\lambda_m}=u_n+\Big[\frac{(T-\lambda_nI)u_n}{\lambda_n}-\frac{(T-\lambda_mI)u_m}{\lambda_m}-u_m\Big].
$$

The bracket lies in \(E_{n-1}\), so the norm is at least \(\operatorname{dist}(u_n,E_{n-1})\ge\frac12\). If \(\lambda\ne0\), then \(Tu_n/\lambda_n\) has a convergent subsequence because \(T\) is compact, which contradicts this. Hence \(\lambda=0\). ∎
:::

:::fix 교정
노트는 "\(\lim\|Tu_n/\lambda_n-Tu_m/\lambda_m\|\)이 diverges"라고 적었다. 발산하는 것이 아니라 \(\frac12\) 이상으로 떨어져 있어 convergent subsequence가 없는 것이고, 그것이 compactness에 모순이다.
:::

:::proof (c)
For \(n\ge1\) the set \(\sigma(T)\cap\{|\lambda|\ge1/n\}\) is compact. It is finite or empty: if it had infinitely many distinct points, by Bolzano–Weierstrass a sequence of them would converge to a limit \(\lambda\) with \(|\lambda|\ge1/n\), contradicting Lemma 6.2. So if \(\sigma(T)\setminus\{0\}\) is infinite, it can be listed as a sequence converging to \(0\). ∎
:::

:::note
Roughly, a compact operator looks like the infinite diagonal matrix \(\operatorname{diag}(1,\frac12,\frac14,\dots)\) with entries tending to \(0\). It has a smoothing effect: it makes a complicated structure simple.
:::
