---
chapter: Chapter 12. The Maximum Modulus Principle
title: 12.2 Möbius Transformations and Schwarz–Pick
---
:::def Definition 12.3
For \(\alpha\in\mathbb D\),

$$
\varphi_\alpha(z)=\frac{z-\alpha}{1-\bar\alpha z}.
$$
:::

:::thm Theorem 12.4
Fix \(\alpha\in\mathbb D\).

(1) \(\varphi_\alpha(\alpha)=0\), \(\varphi_\alpha(0)=-\alpha\), \(\varphi_\alpha'(0)=1-|\alpha|^2\), \(\varphi_\alpha'(\alpha)=\dfrac{1}{1-|\alpha|^2}\).

(2) \(\varphi_\alpha:\mathbb D\to\mathbb D\) is one-to-one and onto.

(3) \(\varphi_\alpha(\mathbb D)=\mathbb D\), \(\varphi_\alpha(\mathbb T)=\mathbb T\), and

$$
1-|\varphi_\alpha(z)|^2=\frac{(1-|\alpha|^2)(1-|z|^2)}{|1-\bar\alpha z|^2}.
$$

(4) \(\varphi_\alpha^{-1}=\varphi_{-\alpha}\).
:::

:::proof
(1) Clearly \(\varphi_\alpha(\alpha)=0\), \(\varphi_\alpha(0)=-\alpha\), and

$$
\varphi_\alpha'(z)=\frac{(1-\bar\alpha z)+\bar\alpha(z-\alpha)}{(1-\bar\alpha z)^2}=\frac{1-|\alpha|^2}{(1-\bar\alpha z)^2}.
$$

(2), (4) \(\varphi_\alpha\) is holomorphic except at \(1/\bar\alpha\) \((\alpha\ne0)\), which lies outside \(\bar{\mathbb D}\), and

$$
\varphi_{-\alpha}(\varphi_\alpha(z))=\frac{\varphi_\alpha(z)+\alpha}{1+\bar\alpha\varphi_\alpha(z)}=\frac{z-\alpha+\alpha-|\alpha|^2z}{1-\bar\alpha z+\bar\alpha z-|\alpha|^2}=\frac{z(1-|\alpha|^2)}{1-|\alpha|^2}=z .
$$

So \(\varphi_\alpha^{-1}=\varphi_{-\alpha}\), and \(\varphi_\alpha\) is one-to-one.

(3) For \(t\in\mathbb R\),

$$
\Big|\frac{e^{it}-\alpha}{1-\bar\alpha e^{it}}\Big|=\frac{|e^{it}-\alpha|}{|e^{-it}-\bar\alpha|}=\frac{|e^{it}-\alpha|}{|\overline{e^{it}-\alpha}|}=1,
$$

so \(\varphi_\alpha(\mathbb T)=\mathbb T\). By the maximum modulus theorem (노트는 open mapping theorem), \(\varphi_\alpha(\mathbb D)\subset\mathbb D\), and likewise \(\varphi_{-\alpha}(\mathbb D)\subset\mathbb D\). Hence \(\varphi_\alpha(\mathbb D)=\mathbb D\). ∎
:::

:::thm Schwarz–Pick lemma
Let \(f: \mathbb D\to\mathbb D\) be holomorphic. Then

(1) \(\displaystyle\Big|\frac{f(z)-f(w)}{1-\overline{f(w)}f(z)}\Big|\le\Big|\frac{z-w}{1-\bar wz}\Big|\) for all \(z,w\in\mathbb D\),

(2) \(\displaystyle|f'(z)|\le\frac{1-|f(z)|^2}{1-|z|^2}\) for all \(z\in\mathbb D\).

Equality in (1) for some \(z\ne w\), or in (2) at \(z=w\), holds iff \(f(z)=\varphi_{-f(w)}(\lambda\varphi_w(z))\) for some \(\lambda\in\mathbb T\).
:::

:::proof
Let \(z,w\in\mathbb D\) and apply the Schwarz lemma to

$$
g=\varphi_{f(w)}\circ f\circ\varphi_{-w}:\mathbb D\to\mathbb D,\qquad g(z)=\frac{f(\varphi_{-w}(z))-f(w)}{1-\overline{f(w)}f(\varphi_{-w}(z))}.
$$

Then \(g(0)=\varphi_{f(w)}(f(\varphi_{-w}(0)))=\varphi_{f(w)}(f(w))=0\). Hence \(|g(z)|\le|z|\) and \(|g'(0)|\le1\). Replacing \(z\) by \(\varphi_w(z)\) gives (1); computing \(g'(0)=\varphi_{f(w)}'(f(w))\,f'(w)\,\varphi_{-w}'(0)\) gives (2). ∎
:::

:::fix 교정
노트의 (1) 왼쪽 denominator는 \(1-\overline{f(z)}f(w)\)로 적혀 있다(absolute value는 같다). 증명 속 \(g(z)\)의 numerator \(z-f(\varphi_{-w}(z))\)는 \(f(\varphi_{-w}(z))-f(w)\)이다.
:::

:::thm Theorem 12.6
Suppose \(f\in H(\mathbb D)\) maps \(\mathbb D\) one-to-one onto \(\mathbb D\). Then there are \(\lambda\in\mathbb T\) and \(\alpha\in\mathbb D\) with \(f(\alpha)=0\) such that \(f=\lambda\varphi_\alpha\).
:::

:::proof
There is a unique \(\alpha\) with \(f(\alpha)=0\). Let \(g=f^{-1}:\mathbb D\to\mathbb D\), holomorphic by the inverse mapping theorem; \(g(0)=\alpha\). By Schwarz–Pick,

$$
|f'(\alpha)|\le\frac{1-|f(\alpha)|^2}{1-|\alpha|^2}=\frac{1}{1-|\alpha|^2},\qquad|g'(0)|\le\frac{1-|g(0)|^2}{1-0^2}=1-|\alpha|^2 .
$$

So \(|f'(\alpha)\,g'(0)|\le1\). But \(g\circ f=\mathrm{id}\) gives \((g\circ f)'(\alpha)=g'(f(\alpha))f'(\alpha)=g'(0)f'(\alpha)=1\). Hence both inequalities are equalities:

$$
|f'(\alpha)|=\frac{1}{1-|\alpha|^2}=\varphi_\alpha'(\alpha),\qquad|g'(0)|=1-|\alpha|^2 .
$$

By the equality case of Schwarz–Pick, \(f=\lambda\varphi_\alpha\) with a constant \(\lambda\in\mathbb T\). ∎
:::

:::fix 교정
노트의 마지막 줄 "\(f(\alpha)=\lambda\varphi_\alpha\)"는 \(f=\lambda\varphi_\alpha\)이다.
:::
