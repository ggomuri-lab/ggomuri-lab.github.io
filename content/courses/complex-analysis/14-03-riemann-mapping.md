---
chapter: Chapter 14. Conformal Mapping
title: 14.3 The Riemann Mapping Theorem
---
:::thm Theorem 14.8 (Riemann mapping theorem)
Let \(\Omega\) be a simply connected region, \(\Omega\subsetneq\mathbb C\). Then there is a holomorphic \(f: \Omega\to\mathbb D\) which is one-to-one and onto.
:::

Let \(\Sigma\) be the class of all **one-to-one** holomorphic functions from \(\Omega\) into \(\mathbb D\).

:::fix 교정
노트는 \(\Sigma\)를 "\(\Omega\)에서 \(\mathbb D\)로 가는 모든 holo function"로 정의한다. 증명 전체가 \(\Sigma\)의 element가 one-to-one임을 쓴다.
:::

:::proof Step 1. \(\Sigma\ne\emptyset\)
Take \(w_0\in\mathbb C\setminus\Omega\). By 13.11 (j), there is \(\varphi\in H(\Omega)\) with \(\varphi^2(z)=z-w_0\). \(\varphi^2\) is zero free and one-to-one, so \(\varphi\) is one-to-one and zero free. \(\varphi\) is nonconstant, so by the open mapping theorem \(D(a;r)\subset\varphi(\Omega)\) for some \(a\) and \(r>0\). We may assume \(0<r<|a|\) (\(a=0\)이면 \(D(0;r)\subset\varphi(\Omega)\)인데 \(\varphi\)는 zero free).

Claim: \(\varphi(\Omega)\cap D(-a;r)=\emptyset\). Suppose \(\varphi(z_1)\in D(-a;r)\). Then

$$
|\varphi(z_1)-(-a)|<r\iff|a-(-\varphi(z_1))|<r\iff-\varphi(z_1)\in D(a;r)\subset\varphi(\Omega),
$$

so there is \(z_2\in\Omega\) with \(\varphi(z_2)=-\varphi(z_1)\). Then \(\varphi^2(z_2)=\varphi^2(z_1)\), hence \(z_1=z_2\), hence \(\varphi(z_1)=-\varphi(z_1)=0\): contradiction with zero free.

By the claim \(|\varphi(z)+a|\ge r\) on \(\Omega\) (open mapping이므로 equality도 없다), so \(\dfrac{r}{\varphi(z)+a}\in\mathbb D\). Therefore \(\dfrac{r}{\varphi+a}\in\Sigma\).
:::

:::fix 교정
노트는 \(\varphi^2(z_2)=-\varphi^2(z_1)\)로 적었다. \(\varphi(z_2)=-\varphi(z_1)\)을 제곱하면 \(\varphi^2(z_2)=\varphi^2(z_1)\)이다.
:::

:::thm Step 2
If \(\psi\in\Sigma\), \(\psi(\Omega)\subsetneq\mathbb D\), and \(z_0\in\Omega\), then there is \(\psi_1\in\Sigma\) with \(|\psi_1'(z_0)|>|\psi'(z_0)|\).

(onto가 아니면 derivative의 absolute value가 max가 될 수 없다.)
:::

:::proof Step 2
Pick \(\alpha\in\mathbb D\setminus\psi(\Omega)\). Then \(\varphi_\alpha\circ\psi\) is zero free and in \(\Sigma\), where \(\varphi_\alpha(z)=\dfrac{z-\alpha}{1-\bar\alpha z}\). By 13.11 (j) there is \(g\in H(\Omega)\) with \(g^2=\varphi_\alpha\circ\psi\). \(g\) is one-to-one (\(g^2\)이 1-1이면 \(g\)도 1-1) and zero free, so \(g\in\Sigma\). Let \(\beta=g(z_0)\) and \(\psi_1=\varphi_\beta\circ g\). Then \(\psi_1\in\Sigma\) and \(\psi_1(z_0)=0\).

With \(S(w)=w^2\),

$$
\psi=\varphi_\alpha^{-1}\circ g^2=\varphi_\alpha^{-1}\circ S\circ g=\varphi_\alpha^{-1}\circ S\circ\varphi_\beta^{-1}\circ\psi_1=F\circ\psi_1,\qquad F=\varphi_\alpha^{-1}\circ S\circ\varphi_{-\beta}.
$$

\(F: \mathbb D\to\mathbb D\) is holomorphic, so by the Schwarz–Pick lemma

$$
|F'(0)|\le1-|F(0)|^2\le1 .
$$

Equality \(|F'(0)|=1\) would force \(F\) to be a rotation, but \(F\) is not one-to-one (\(S\) 때문에). So \(|F'(0)|<1\). By the chain rule \(\psi'(z_0)=F'(\psi_1(z_0))\,\psi_1'(z_0)=F'(0)\,\psi_1'(z_0)\), hence

$$
|\psi'(z_0)|<|\psi_1'(z_0)| .\quad∎
$$
:::

:::fix 교정
노트의 마지막 두 줄 \(\psi^{-1}(z_0)\)는 \(\psi'(z_0)\)이다. Step 3의 "by Step 1, \(\exists h\)"는 Step 1(\(\Sigma\ne\emptyset\))과 아래의 Montel 논법을 함께 가리킨다.
:::

:::proof Step 3. maximum를 갖는 \(h\)
Let \(\eta=\sup_{\psi\in\Sigma}|\psi'(z_0)|\). \(\eta>0\) (\(\because\) one-to-one holomorphic function has nonzero derivative).

\(\Sigma\) is a normal family (모두 disc 안의 값이라 uniformly bounded, Montel). Pick \(h_1,h_2,\dots\in\Sigma\) with \(|h_n'(z_0)|\to\eta\). By Montel's theorem we may assume (subsequence) that \(h_n\to h\) u.o.c.s. of \(\Omega\). By the corollary of Hurwitz, \(h\) is one-to-one or constant. By Theorem 10.28, \(h'(z_0)=\lim h_n'(z_0)\), so \(|h'(z_0)|=\eta>0\); hence \(h\) is not constant, and \(h\) is one-to-one.

\(|h|\le1\)이고 constant이 아니므로 open mapping theorem에 의해 \(h(\Omega)\subset\mathbb D\), 즉 \(h\in\Sigma\). By Step 2, \(h\) must be onto (아니면 \(\eta\)보다 큰 값이 생긴다). Therefore \(h: \Omega\to\mathbb D\) is one-to-one and onto. ∎
:::
