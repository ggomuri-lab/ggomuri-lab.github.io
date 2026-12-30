:::thm Theorem 10.24 (maximum modulus theorem)
\(\Omega\)가 region, \(f\in H(\Omega)\)라 하자. \(|f|\)가 (\(\Omega\) 안에서) maximum을 가지면 \(f\)는 \(\Omega\)에서 constant이다.
:::

:::proof
\(|f|\)가 \(z_0\in\Omega\)에서 local maximum을 갖는다고 하자. 모든 작은 \(r>0\)에 대해 (MVP에 의해)

$$
f(z_0)=\frac{1}{2\pi}\int_0^{2\pi}f(z_0+re^{i\theta})\,d\theta,
$$

이고 \(|f(z_0)|^2\ge|f(z_0+re^{i\theta})|^2\)이다. Parseval's identity를 쓰면

$$
|f(z_0)|^2\ge\frac{1}{2\pi}\int_0^{2\pi}|f(z_0+re^{i\theta})|^2d\theta
=\sum_{n=0}^{\infty}\left|\frac{f^{(n)}(z_0)}{n!}\right|^2r^{2n}
=|f(z_0)|^2+\sum_{n=1}^{\infty}\left|\frac{f^{(n)}(z_0)}{n!}\right|^2r^{2n}.
$$

따라서 \(n=1,2,3,\dots\)에서 \(f^{(n)}(z_0)=0\)이므로 \(D(z_0;r)\)에서 \(f=f(z_0)\)이고, identity theorem에 의해 \(f\equiv f(z_0)\)이다. ∎
:::

:::thm Corollary
region \(\Omega\)에서 \(|f|\)가 constant이면 (\(f\in H(\Omega)\)) \(f\)는 \(\Omega\)에서 constant이다.
:::

:::thm Theorem 10.23 (Liouville)
모든 bounded entire function은 constant이다.
:::

:::proof
\(\mathbb C\)에서 \(|f|\le M\)이라 하자. 임의의 \(r>0\)에 대해 \(a=0\)에서 Parseval's identity를 쓰면

$$
M^2\ge\frac{1}{2\pi}\int_0^{2\pi}|f(re^{i\theta})|^2d\theta=\sum_{n=0}^{\infty}\left|\frac{f^{(n)}(0)}{n!}\right|^2r^{2n}.
$$

\(r\to\infty\)일 때 우side가 bounded이므로 모든 \(n\ge1\)에서 \(f^{(n)}(0)=0\)이다. 따라서 \(f(z)=f(0)\)이다. ∎
:::

:::fix 교정
노트는 "\(M^2\ge|f(0)|^2=\frac{1}{2\pi}\int|f|^2\) (by MVP)"로 적었다. mean value property는 \(f\) 자체에 대한 등식이고 \(|f(0)|^2\)에는 inequality \(\le\)만 성립한다. 필요한 것은 \(M^2\ge\frac1{2\pi}\int|f|^2\)이다.
:::

:::thm Theorem 10.25 (fundamental theorem of algebra)
degree \(n\)인 모든 complex polynomial은 multiplicity를 세어 정확히 \(n\)개의 zero를 갖는다.
:::

:::proof
\(P(z)=a_nz^n+a_{n-1}z^{n-1}+\dots+a_0\), \(a_n\ne0\), \(n\ge1\)이라 하자. 그러면

$$
|P(z)|\ge|z|^n\left(|a_n|-\frac{|a_{n-1}|}{|z|}-\dots-\frac{|a_1|}{|z|^{n-1}}-\frac{|a_0|}{|z|^n}\right)\longrightarrow\infty\quad\text{as }|z|\to\infty .
$$

\(\min_{|z|=r}|P(z)|>|P(0)|\)인 \(r>0\)를 택한다. \(P\)가 zero를 갖지 않으면 \(f=1/P\)는 entire이고 \(|f(0)|>\max_{|z|=r}|f(z)|\)가 되어 maximum modulus theorem에 contradiction이다 (entire function이 constant이 아니면 maximum를 가질 수 없다). 따라서 \(P\)는 적어도 하나의 zero를 갖는다.

$$
P(z)=(z-z_1)\,Q(z),\qquad\deg Q=n-1 .
$$

같은 논법을 계속하면 \(P(z)=a_n(z-z_1)(z-z_2)\cdots(z-z_n)\)이다. ∎
:::

:::fix 교정
노트의 아래로부터의 평가에는 괄호 안이 \(+\)로 되어 있다. lower bound는 triangle inequality에 따라 \(|a_n|\)에서 나머지를 **빼야** 한다.
:::

:::thm Theorem 10.26 (Cauchy estimates)
\(f\in H(\bar D(a;r))\)이면

$$
\left|\frac{f^{(n)}(a)}{n!}\right|\le\frac{1}{r^n}\max_{|z-a|=r}|f(z)| .
$$
:::

:::proof
\(z=a+re^{i\theta}\)로 두고 Parseval's identity를 쓰면

$$
\sum_{n=0}^{\infty}\left|\frac{f^{(n)}(a)}{n!}\right|^2r^{2n}=\frac{1}{2\pi}\int_0^{2\pi}|f(a+re^{i\theta})|^2d\theta\le\max_{|z-a|=r}|f(z)|^2 .
$$

각 항은 합보다 작거나 같으므로 \(\left|\dfrac{f^{(n)}(a)}{n!}\right|r^n\le\max_{|z-a|=r}|f(z)|\)이다. ∎
:::

:::note Remark (maximum modulus on the boundary)
\(\Omega\)가 bounded, connected (open)이고 \(f\in H(\Omega)\cap C(\bar\Omega)\)라 하자. \(f\)가 \(\bar\Omega\)에서 continuous이므로 \(|f|\)는 \(\bar\Omega\)에서 max를 가지며, 이는 \(\partial\Omega\)에서 attain되어야 한다 (interior에서 최대면 constant). 따라서

$$
\max_{\bar\Omega}|f|=\max_{\partial\Omega}|f| .
$$
:::
