---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.11 Isolated Singularities
---
:::def Definition 10.19 (isolated singularity)
If \(f\) is holomorphic in a deleted neighborhood of \(a\), \(f\) has an **isolated singularity** at \(a\). (\(a\)를 제외한 neighborhood에서 holo이면 \(a\)는 isolated singularity.)
:::

:::def Definition (removable singularity)
Let \(a\) be an isolated singularity of \(f\). \(a\) is a **removable singularity** if \(f\) extends to a holomorphic function near \(a\).
:::

:::ex Example

$$
f(z)=\frac{\sin z}{z}=1-\frac{z^2}{3!}+\frac{z^4}{5!}-\cdots
$$

The series is entire, so \(z=0\) is removable.
:::

:::thm Theorem 10.20 (Riemann)
Let \(a\) be an isolated singularity of \(f\) with \(\lim_{z\to a}(z-a)f(z)=0\). Then \(a\) is removable.
:::

:::proof
Define

$$
h(z)=\begin{cases}(z-a)^2f(z), & z\ne a,\\ 0, & z=a.\end{cases}
$$

There is \(r>0\) with \(h\in H(D'(a;r))\). Moreover

$$
\lim_{z\to a}\frac{h(z)-h(a)}{z-a}=\lim_{z\to a}(z-a)f(z)=0,
$$

so \(h'(a)=0\) and \(h\in H(D(a;r))\). By Theorem 10.16, for all \(z\in D(a;r)\),

$$
h(z)=\sum_{n=0}^{\infty}c_n(z-a)^n=\sum_{n=2}^{\infty}c_n(z-a)^n\quad(\because c_0=h(a)=0,\ c_1=h'(a)=0)
$$

$$
=(z-a)^2\sum_{n=2}^{\infty}c_n(z-a)^{n-2}=(z-a)^2\sum_{n=0}^{\infty}c_{n+2}(z-a)^n .
$$

Hence \(f(z)=\sum_{n=0}^{\infty}c_{n+2}(z-a)^n\) for \(z\in D'(a;r)\): \(f\) extends to a holomorphic function near \(a\). ∎
:::

:::note Remark (1)
\(f\) has a removable singularity at \(a\) \(\iff\) \(f\) extends holomorphically near \(a\).
:::

:::thm Remark (2): the following are equivalent for an isolated singularity \(a\)
(a) \(f\) is bounded in some \(D'(a;r)\).

(b) \(\lim_{z\to a}(z-a)f(z)=0\).

(c) \(f\) has a removable singularity at \(a\).
:::

:::proof
(b) \(\Rightarrow\) (c): by Riemann's theorem.

(c) \(\Rightarrow\) (a): the extension of \(f\) is continuous at \(a\). With \(\varepsilon=1\) there is \(\delta>0\) such that \(|f(z)|\le1+|\tilde f(a)|\) for \(0<|z-a|<\delta\).

(a) \(\Rightarrow\) (b): there is \(M<\infty\) with \(|f(z)|\le M\) on \(D'(a;r)\), so \(|(z-a)f(z)|\le|z-a|\,M\to0\). ∎
:::

:::fix 교정
노트의 (c) ⇒ (a)는 \(D'(a;r)\) 안의 점 \(z_0\)에서의 continuity만 써서 local bounded를 얻는다. \(a\) 근처에서 bounded임을 보이려면 확장한 function의 \(a\)에서의 continuity를 써야 한다.
:::

:::thm Theorem 10.21
Let \(a\) be a non-removable isolated singularity of \(f\). Then one of the following holds.

(1) **Pole of order \(m\):** there are a positive integer \(m\) and \(c_1,\dots,c_m\in\mathbb C\), \(c_m\ne0\), such that

$$
f(z)=\underbrace{\sum_{k=1}^{m}\frac{c_k}{(z-a)^k}}_{\text{singular (principal) part}}+\;(\text{holomorphic near }a),
$$

i.e. \(f(z)-\sum_{k=1}^m c_k(z-a)^{-k}\) has a removable singularity at \(a\).

(2) **Casorati–Weierstrass:** for each \(r>0\) with \(D'(a;r)\subset\Omega\), \(f(D'(a;r))\) is dense in \(\mathbb C\). In this case \(a\) is called an **essential singularity** of \(f\).

(2) \(\iff\) for each \(w\) there is \(z_n\to a\) with \(f(z_n)\to w\).
:::

:::proof
Suppose (2) does not hold. Then there are \(r>0\), \(\delta>0\) and \(w\in\mathbb C\) with \(D'(a;r)\subset\Omega\) and \(f(D'(a;r))\cap D(w;\delta)=\emptyset\), i.e.

$$
|f(z)-w|\ge\delta\qquad\forall z\in D'(a;r).
$$

Let \(g(z)=\dfrac{1}{f(z)-w}\in H(D'(a;r))\). Since \(|g|\le1/\delta\), by Remark (2) \(g\) has a removable singularity at \(a\); extend it.

Suppose \(g(a)\ne0\). Then on a smaller disc \(|g(z)|\ge\frac12|g(a)|>0\), i.e. \(|f(z)-w|\le\dfrac{2}{|g(a)|}\). So \(f\) is bounded near \(a\), and by Riemann's theorem \(a\) is removable — a contradiction.

Therefore \(g(a)=0\) and \(g\not\equiv0\). By Theorem 10.18 there is a unique positive integer \(m\) with \(g(z)=(z-a)^m h(z)\), \(h\in H(D(a;r))\), \(h(a)\ne0\). Hence

$$
f(z)-w=\frac{1}{(z-a)^m}\cdot\frac{1}{h(z)},
$$

where \(1/h\) is holomorphic near \(a\), so \(\dfrac{1}{h(z)}=\sum_{k=0}^{\infty}b_k(z-a)^k\). Then

$$
f(z)=\sum_{k=0}^{\infty}b_k(z-a)^{k-m}+w=\sum_{k=0}^{m-1}\frac{b_k}{(z-a)^{m-k}}+\sum_{k=m+1}^{\infty}b_k(z-a)^{k-m}+w+b_m .
$$

Putting \(c_k=b_{m-k}\) \((k=1,\dots,m)\),

$$
f(z)=\sum_{k=1}^{m}\frac{c_k}{(z-a)^k}+\sum_{k=m+1}^{\infty}b_k(z-a)^{k-m}+w+b_m,
$$

so (1) holds. ∎
:::

:::fix 교정
노트는 \(g(a)\ne0\)인 경우의 contradiction을 "\(f\)가 continuous가 아니므로"라고 설명한다. 실제 contradiction은 \(f\)가 \(a\) 근처에서 bounded가 되어 \(a\)가 제거 가능 singularity가 된다는 것이다.
:::

:::note Remark
For an isolated singularity \(a\): \(\lim_{z\to a}|f(z)|=\infty\) \(\iff\) not removable (not bounded) and not essential \(\iff\) \(f\) has a **pole** at \(a\).
:::

:::thm Theorem (Picard)
If \(a\) is an essential singularity of \(f\), the equation \(f(z)=w\) has infinitely many solutions in every small \(D'(a;r)\), except possibly for one value of \(w\).
:::

:::ex Example: \(f(z)=e^{1/z}\)
\(z=0\) is an essential singularity, since

$$
e^{1/z}=1+\underbrace{\sum_{n=1}^{\infty}\frac{1}{n!}\frac{1}{z^n}}_{\text{singular part}}\qquad(z\ne0).
$$

\(e^z=w\) \((w\ne0)\)의 해는 \(2\pi i\) 주기로 반복된다. 따라서 \(e^{1/z}=w\)는 \(z_k=1/(\operatorname{Log}w+2\pi ik)\)라는 무수히 많은 해를 가지며 이 해들은 \(0\)에 모인다. 예외는 \(w=0\) 하나다.
:::
