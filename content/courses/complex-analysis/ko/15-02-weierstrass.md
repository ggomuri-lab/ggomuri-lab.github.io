:::def Definition 15.7 (elementary factors)
\(E_0(z)=1-z\)이고, \(p=1,2,3,\dots\)에 대해

$$
E_p(z)=(1-z)\exp\Big(z+\frac{z^2}{2}+\dots+\frac{z^p}{p}\Big)\in H(\mathbb C).
$$

\(E_p(1)=0\), \(E_p(0)=1\)이다.
:::

:::thm Lemma 15.8
모든 정수 \(p\ge0\)과 \(|z|\le1\)에 대해

$$
|1-E_p(z)|\le|z|^{p+1}.
$$
:::

:::proof
\(p=0\)이면 \(|1-E_0(z)|=|z|\)이다. \(p\ge1\)이라 하자. \(E_p(0)=1\)이고 \(E_p'(w)=-w^p\exp\big(w+\dots+\frac{w^p}{p}\big)\)이므로

$$
1-E_p(z)=-\int_0^zE_p'(w)\,dw=\int_0^zw^p\exp\Big(w+\frac{w^2}{2}+\dots+\frac{w^p}{p}\Big)dw .
$$

\(a_n\ge0\)으로 \(\exp\big(w+\dots+\frac{w^p}{p}\big)=\sum_{n=0}^\infty a_nw^n\)이라 쓰자. uniform convergence에 의해

$$
1-E_p(z)=\sum_{n=0}^\infty a_n\int_0^zw^{n+p}\,dw=\sum_{n=0}^\infty\frac{a_n}{n+p+1}z^{n+p+1}=z^{p+1}\sum_{n=0}^\infty\frac{a_n}{n+p+1}z^n .
$$

모든 coefficient가 음이 아니므로 \(|z|\le1\)에서

$$
\frac{|1-E_p(z)|}{|z|^{p+1}}\le\sum_{n=0}^\infty\frac{a_n}{n+p+1}=1-E_p(1)=1.\quad∎
$$
:::

:::thm Theorem 15.9
\(z_n\in\mathbb C\setminus\{0\}\), \(r_n=|z_n|\to\infty\)이고, \(\{p_n\}\)이 다음을 만족하는 음이 아닌 정수라 하자.

$$
\sum_{n=1}^\infty\Big(\frac{r}{r_n}\Big)^{p_n+1}<\infty\qquad\forall r>0.
$$

그러면 \(P(z)=\displaystyle\prod_{n=1}^\infty E_{p_n}\Big(\frac{z}{z_n}\Big)\)는 entire이고, \(m(P;\alpha)\)는 sequence \(z_1,z_2,\dots\)에 \(\alpha\)가 나타나는 횟수이다.
:::

:::note Remark
(1) 그런 \(\{p_n\}\)은 항상 있다. 예: \(p_n=n\).

(2) \(z_n=n\)이면 \(p_n=1\)로 충분하다(\(\sum(r/n)^2<\infty\)).
:::

:::proof
\(r>0\)를 고정하고 \(n\ge N\)에서 \(r/r_n<1\)인 \(N\)을 택한다 (\(\because r_n\to\infty\)). \(|z|\le r\), \(n\ge N\)이면 \(|z/z_n|\le1\)이므로 Lemma 15.8에 의해

$$
\Big|1-E_{p_n}\Big(\frac{z}{z_n}\Big)\Big|\le\Big|\frac{z}{z_n}\Big|^{p_n+1}\le\Big(\frac{r}{r_n}\Big)^{p_n+1}.
$$

따라서 \(\sum\big|1-E_{p_n}(z/z_n)\big|\)은 \(\mathbb C\)의 compact subset에서 uniformly converge한다 (Weierstrass M-test). Theorem 15.6에 의해 곱은 \(\mathbb C\)에서 u.o.c.s. converge하고 말한 zero를 갖는다. ∎
:::

:::thm Theorem 15.10 (Weierstrass factorization theorem)
\(f\)가 entire, \(f\not\equiv0\), \(m=m(f;0)\), \(z_1,z_2,\dots\)가 \(f\)의 0이 아닌 zero (multiplicity만큼 반복해서 적는다)라 하자. 그러면 다음이 성립하는 음이 아닌 정수 \(p_n\)과 entire \(g\)가 있다.

$$
f(z)=z^me^{g(z)}\prod_{n=1}^\infty E_{p_n}\Big(\frac{z}{z_n}\Big).
$$

(polynomial이 아닌 임의의 entire function의 factorization.)
:::

:::proof
\(|z_n|\to\infty\)이다 (아니면 \(f\equiv0\)). \(\prod E_{p_n}(z/z_n)\)이 정확히 \(z_1,z_2,\dots\)에서 zero를 갖는 entire function이 되도록 \(p_n\)을 택한다. 그러면

$$
\frac{f(z)}{z^m\prod_{n}E_{p_n}(z/z_n)}
$$

는 entire (\(0\)은 removable)이고 simply connected인 \(\mathbb C\)에서 zero free이다. 따라서 어떤 entire \(g\)에 대해 \(e^{g(z)}\)와 같다. ∎

zero가 유한 개면 product도 finite product이다.
:::

:::note Remark
이 factorization은 **unique하지 않다**.
:::

:::thm A general result
\(A\subset\Omega\)가 \(\Omega\) 안에 limit point를 갖지 않고 (따라서 \(A\)는 countable), 각 \(\alpha\in A\)에 양의 정수 \(m(\alpha)\)를 대응시키자. 그러면 \(Z(f)=A\)이고 모든 \(\alpha\in A\)에서 \(m(f;\alpha)=m(\alpha)\)인 \(f\in H(\Omega)\)가 있다.
:::

:::note
노트에는 증명 없이 결과만 적혀 있다.
:::

:::thm Theorem 15.12
\(f\)가 \(\Omega\)에서 meromorphic이면 \(f=g/h\)인 \(g,h\in H(\Omega)\)가 있다.
:::

:::proof
\(A\)를 \(\Omega\) 안의 \(f\)의 pole의 set, \(m(\alpha)\)를 \(\alpha\in A\)에서의 pole의 order라 하자. general result에 의해 \(Z(h)=A\), \(m(h;\alpha)=m(\alpha)\)인 \(h\in H(\Omega)\)가 있다. 그러면 \(fh\)는 removable singularity만 가지므로 \(fh\in H(\Omega)\)이다. \(g=fh\)로 둔다. ∎
:::
