:::thm Theorem 14.8 (Riemann mapping theorem)
\(\Omega\)를 simply connected region, \(\Omega\subsetneq\mathbb C\)라 하자. 그러면 one-to-one, onto인 holomorphic \(f: \Omega\to\mathbb D\)가 있다.
:::

\(\Sigma\)를 \(\Omega\)에서 \(\mathbb D\)로 가는 모든 **one-to-one** holomorphic function의 모임이라 하자.

:::fix 교정
노트는 \(\Sigma\)를 "\(\Omega\)에서 \(\mathbb D\)로 가는 모든 holo function"로 정의한다. 증명 전체가 \(\Sigma\)의 element가 one-to-one임을 쓴다.
:::

:::proof Step 1. \(\Sigma\ne\emptyset\)
\(w_0\in\mathbb C\setminus\Omega\)를 잡는다. 13.11 (j)에 의해 \(\varphi^2(z)=z-w_0\)인 \(\varphi\in H(\Omega)\)가 있다. \(\varphi^2\)이 zero free이고 one-to-one이므로 \(\varphi\)는 one-to-one, zero free이다. \(\varphi\)는 nonconstant이므로 open mapping theorem에 의해 어떤 \(a\)와 \(r>0\)에서 \(D(a;r)\subset\varphi(\Omega)\)이다. \(0<r<|a|\)라 가정할 수 있다 (\(a=0\)이면 \(D(0;r)\subset\varphi(\Omega)\)인데 \(\varphi\)는 zero free).

Claim: \(\varphi(\Omega)\cap D(-a;r)=\emptyset\). \(\varphi(z_1)\in D(-a;r)\)라 하자. 그러면

$$
|\varphi(z_1)-(-a)|<r\iff|a-(-\varphi(z_1))|<r\iff-\varphi(z_1)\in D(a;r)\subset\varphi(\Omega),
$$

이므로 \(\varphi(z_2)=-\varphi(z_1)\)인 \(z_2\in\Omega\)가 있다. 그러면 \(\varphi^2(z_2)=\varphi^2(z_1)\), 따라서 \(z_1=z_2\), 따라서 \(\varphi(z_1)=-\varphi(z_1)=0\): zero free에 contradiction.

claim에 의해 \(\Omega\)에서 \(|\varphi(z)+a|\ge r\) (open mapping이므로 equality도 없다)이므로 \(\dfrac{r}{\varphi(z)+a}\in\mathbb D\)이다. 따라서 \(\dfrac{r}{\varphi+a}\in\Sigma\)이다.
:::

:::fix 교정
노트는 \(\varphi^2(z_2)=-\varphi^2(z_1)\)로 적었다. \(\varphi(z_2)=-\varphi(z_1)\)을 제곱하면 \(\varphi^2(z_2)=\varphi^2(z_1)\)이다.
:::

:::thm Step 2
\(\psi\in\Sigma\), \(\psi(\Omega)\subsetneq\mathbb D\), \(z_0\in\Omega\)이면 \(|\psi_1'(z_0)|>|\psi'(z_0)|\)인 \(\psi_1\in\Sigma\)가 있다.

(onto가 아니면 derivative의 absolute value가 max가 될 수 없다.)
:::

:::proof Step 2
\(\alpha\in\mathbb D\setminus\psi(\Omega)\)를 택한다. 그러면 \(\varphi_\alpha\circ\psi\)는 zero free이고 \(\Sigma\)에 속한다 (\(\varphi_\alpha(z)=\dfrac{z-\alpha}{1-\bar\alpha z}\)). 13.11 (j)에 의해 \(g^2=\varphi_\alpha\circ\psi\)인 \(g\in H(\Omega)\)가 있다. \(g\)는 one-to-one (\(g^2\)이 1-1이면 \(g\)도 1-1), zero free이므로 \(g\in\Sigma\)이다. \(\beta=g(z_0)\), \(\psi_1=\varphi_\beta\circ g\)라 하자. 그러면 \(\psi_1\in\Sigma\), \(\psi_1(z_0)=0\)이다.

\(S(w)=w^2\)라 하면

$$
\psi=\varphi_\alpha^{-1}\circ g^2=\varphi_\alpha^{-1}\circ S\circ g=\varphi_\alpha^{-1}\circ S\circ\varphi_\beta^{-1}\circ\psi_1=F\circ\psi_1,\qquad F=\varphi_\alpha^{-1}\circ S\circ\varphi_{-\beta}.
$$

\(F: \mathbb D\to\mathbb D\)는 holomorphic이므로 Schwarz–Pick lemma에 의해

$$
|F'(0)|\le1-|F(0)|^2\le1 .
$$

등arc \(|F'(0)|=1\)이면 \(F\)가 rotation이어야 하는데, \(F\)는 (\(S\) 때문에) one-to-one이 아니다. 따라서 \(|F'(0)|<1\)이다. chain rule에 의해 \(\psi'(z_0)=F'(\psi_1(z_0))\,\psi_1'(z_0)=F'(0)\,\psi_1'(z_0)\)이므로

$$
|\psi'(z_0)|<|\psi_1'(z_0)| .\quad∎
$$
:::

:::fix 교정
노트의 마지막 두 줄 \(\psi^{-1}(z_0)\)는 \(\psi'(z_0)\)이다. Step 3의 "by Step 1, \(\exists h\)"는 Step 1(\(\Sigma\ne\emptyset\))과 아래의 Montel 논법을 함께 가리킨다.
:::

:::proof Step 3. maximum를 갖는 \(h\)
\(\eta=\sup_{\psi\in\Sigma}|\psi'(z_0)|\)라 하자. \(\eta>0\)이다 (\(\because\) one-to-one holomorphic function의 derivative는 0이 아니다).

\(\Sigma\)는 normal family이다 (모두 disc 안의 값이라 uniformly bounded, Montel). \(|h_n'(z_0)|\to\eta\)인 \(h_1,h_2,\dots\in\Sigma\)를 택한다. Montel's theorem에 의해 (subsequence를 잡아) \(\Omega\)에서 \(h_n\to h\) u.o.c.s.라 할 수 있다. Hurwitz의 corollary에 의해 \(h\)는 one-to-one이거나 constant이다. Theorem 10.28에 의해 \(h'(z_0)=\lim h_n'(z_0)\)이므로 \(|h'(z_0)|=\eta>0\), 따라서 \(h\)는 constant가 아니고 one-to-one이다.

\(|h|\le1\)이고 constant이 아니므로 open mapping theorem에 의해 \(h(\Omega)\subset\mathbb D\), 즉 \(h\in\Sigma\)이다. Step 2에 의해 \(h\)는 onto여야 한다 (아니면 \(\eta\)보다 큰 값이 생긴다). 따라서 \(h: \Omega\to\mathbb D\)는 one-to-one, onto이다. ∎
:::
