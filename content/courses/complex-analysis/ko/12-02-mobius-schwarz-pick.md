:::def Definition 12.3
\(\alpha\in\mathbb D\)에 대해

$$
\varphi_\alpha(z)=\frac{z-\alpha}{1-\bar\alpha z}.
$$
:::

:::thm Theorem 12.4
\(\alpha\in\mathbb D\)를 고정한다.

(1) \(\varphi_\alpha(\alpha)=0\), \(\varphi_\alpha(0)=-\alpha\), \(\varphi_\alpha'(0)=1-|\alpha|^2\), \(\varphi_\alpha'(\alpha)=\dfrac{1}{1-|\alpha|^2}\).

(2) \(\varphi_\alpha:\mathbb D\to\mathbb D\)는 one-to-one, onto이다.

(3) \(\varphi_\alpha(\mathbb D)=\mathbb D\), \(\varphi_\alpha(\mathbb T)=\mathbb T\)이고

$$
1-|\varphi_\alpha(z)|^2=\frac{(1-|\alpha|^2)(1-|z|^2)}{|1-\bar\alpha z|^2}.
$$

(4) \(\varphi_\alpha^{-1}=\varphi_{-\alpha}\).
:::

:::proof
(1) 분명히 \(\varphi_\alpha(\alpha)=0\), \(\varphi_\alpha(0)=-\alpha\)이고

$$
\varphi_\alpha'(z)=\frac{(1-\bar\alpha z)+\bar\alpha(z-\alpha)}{(1-\bar\alpha z)^2}=\frac{1-|\alpha|^2}{(1-\bar\alpha z)^2}.
$$

(2), (4) \(\varphi_\alpha\)는 \(\bar{\mathbb D}\) 밖에 있는 \(1/\bar\alpha\) \((\alpha\ne0)\)를 제외하고 holomorphic이며

$$
\varphi_{-\alpha}(\varphi_\alpha(z))=\frac{\varphi_\alpha(z)+\alpha}{1+\bar\alpha\varphi_\alpha(z)}=\frac{z-\alpha+\alpha-|\alpha|^2z}{1-\bar\alpha z+\bar\alpha z-|\alpha|^2}=\frac{z(1-|\alpha|^2)}{1-|\alpha|^2}=z .
$$

따라서 \(\varphi_\alpha^{-1}=\varphi_{-\alpha}\)이고 \(\varphi_\alpha\)는 one-to-one이다.

(3) \(t\in\mathbb R\)에 대해

$$
\Big|\frac{e^{it}-\alpha}{1-\bar\alpha e^{it}}\Big|=\frac{|e^{it}-\alpha|}{|e^{-it}-\bar\alpha|}=\frac{|e^{it}-\alpha|}{|\overline{e^{it}-\alpha}|}=1,
$$

이므로 \(\varphi_\alpha(\mathbb T)=\mathbb T\)이다. maximum modulus theorem (노트는 open mapping theorem)에 의해 \(\varphi_\alpha(\mathbb D)\subset\mathbb D\)이고, 마찬가지로 \(\varphi_{-\alpha}(\mathbb D)\subset\mathbb D\)이다. 따라서 \(\varphi_\alpha(\mathbb D)=\mathbb D\)이다. ∎
:::

:::thm Schwarz–Pick lemma
\(f: \mathbb D\to\mathbb D\)가 holomorphic이라 하자. 그러면

(1) 모든 \(z,w\in\mathbb D\)에서 \(\displaystyle\Big|\frac{f(z)-f(w)}{1-\overline{f(w)}f(z)}\Big|\le\Big|\frac{z-w}{1-\bar wz}\Big|\),

(2) 모든 \(z\in\mathbb D\)에서 \(\displaystyle|f'(z)|\le\frac{1-|f(z)|^2}{1-|z|^2}\).

어떤 \(z\ne w\)에서 (1)의 equality, 또는 \(z=w\)에서 (2)의 equality가 성립할 필요충분조건은 어떤 \(\lambda\in\mathbb T\)에 대해 \(f(z)=\varphi_{-f(w)}(\lambda\varphi_w(z))\)이다.
:::

:::proof
\(z,w\in\mathbb D\)라 하고 다음에 Schwarz lemma를 적용한다.

$$
g=\varphi_{f(w)}\circ f\circ\varphi_{-w}:\mathbb D\to\mathbb D,\qquad g(z)=\frac{f(\varphi_{-w}(z))-f(w)}{1-\overline{f(w)}f(\varphi_{-w}(z))}.
$$

그러면 \(g(0)=\varphi_{f(w)}(f(\varphi_{-w}(0)))=\varphi_{f(w)}(f(w))=0\)이다. 따라서 \(|g(z)|\le|z|\), \(|g'(0)|\le1\)이다. \(z\)를 \(\varphi_w(z)\)로 바꾸면 (1)을 얻고, \(g'(0)=\varphi_{f(w)}'(f(w))\,f'(w)\,\varphi_{-w}'(0)\)을 계산하면 (2)를 얻는다. ∎
:::

:::fix 교정
노트의 (1) 왼쪽 denominator는 \(1-\overline{f(z)}f(w)\)로 적혀 있다(absolute value는 같다). 증명 속 \(g(z)\)의 numerator \(z-f(\varphi_{-w}(z))\)는 \(f(\varphi_{-w}(z))-f(w)\)이다.
:::

:::thm Theorem 12.6
\(f\in H(\mathbb D)\)가 \(\mathbb D\)를 \(\mathbb D\) 위로 one-to-one onto로 보낸다고 하자. 그러면 \(f(\alpha)=0\)인 \(\alpha\in\mathbb D\)와 \(\lambda\in\mathbb T\)가 있어 \(f=\lambda\varphi_\alpha\)이다.
:::

:::proof
\(f(\alpha)=0\)인 \(\alpha\)는 유일하다. \(g=f^{-1}:\mathbb D\to\mathbb D\)는 inverse mapping theorem에 의해 holomorphic이고 \(g(0)=\alpha\)이다. Schwarz–Pick에 의해

$$
|f'(\alpha)|\le\frac{1-|f(\alpha)|^2}{1-|\alpha|^2}=\frac{1}{1-|\alpha|^2},\qquad|g'(0)|\le\frac{1-|g(0)|^2}{1-0^2}=1-|\alpha|^2 .
$$

따라서 \(|f'(\alpha)\,g'(0)|\le1\)이다. 그런데 \(g\circ f=\mathrm{id}\)에서 \((g\circ f)'(\alpha)=g'(f(\alpha))f'(\alpha)=g'(0)f'(\alpha)=1\)이다. 그러므로 두 inequality 모두 equality이다.

$$
|f'(\alpha)|=\frac{1}{1-|\alpha|^2}=\varphi_\alpha'(\alpha),\qquad|g'(0)|=1-|\alpha|^2 .
$$

Schwarz–Pick의 equality 조건에 의해 constant \(\lambda\in\mathbb T\)로 \(f=\lambda\varphi_\alpha\)이다. ∎
:::

:::fix 교정
노트의 마지막 줄 "\(f(\alpha)=\lambda\varphi_\alpha\)"는 \(f=\lambda\varphi_\alpha\)이다.
:::
