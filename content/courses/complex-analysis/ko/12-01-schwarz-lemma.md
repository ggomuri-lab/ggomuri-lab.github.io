:::thm Theorem 12.2 (Schwarz lemma)
\(f\in H^\infty\), \(f: \mathbb D\to\mathbb C\), \(\|f\|_\infty\le1\), \(f(0)=0\)이라 하자. 그러면

(1) 모든 \(z\in\mathbb D\)에서 \(|f(z)|\le|z|\),

(2) \(|f'(0)|\le1\).

어떤 \(z\ne0\)에서 (1)의 equality, 또는 (2)의 equality가 성립할 필요충분조건은 어떤 \(\lambda\in\mathbb T\)에 대해 \(f(z)=\lambda z\) (rotation)이다.
:::

:::proof
\(f(0)=0\)이므로 \(f(z)/z\)는 \(0\)에서 removable singularity를 갖는다. 따라서 \(f(z)=zg(z)\)인 \(g\in H(\mathbb D)\)가 있다. \(0<r<1\), \(z\in D(0;r)\)에 대해 maximum modulus theorem에 의해

$$
|g(z)|\le\max_\theta\frac{|f(re^{i\theta})|}{r}\le\frac1r\qquad(\because\ \|f\|_\infty\le1).
$$

\(r\to1\)로 보내면 모든 \(z\in\mathbb D\)에서 \(|g(z)|\le1\), 즉 \(|f(z)|\le|z|\)이다.

$$
f'(0)=\lim_{z\to0}\frac{f(z)-f(0)}{z-0}=\lim_{z\to0}\frac{f(z)}{z}=g(0),
$$

이므로 \(|f'(0)|\le1\)이다.

어떤 \(z\in\mathbb D\)에서 \(|g(z)|=1\)이면 maximum modulus theorem에 의해 \(g\)는 constant이고, \(\lambda\in\mathbb T\)로 \(f(z)=\lambda z\)이다. 역은 분명하다. ∎
:::
