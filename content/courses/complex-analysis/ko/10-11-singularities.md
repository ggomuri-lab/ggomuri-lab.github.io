:::def Definition 10.19 (isolated singularity)
\(f\)가 \(a\)의 deleted neighborhood에서 holomorphic이면 \(f\)는 \(a\)에서 **isolated singularity**를 갖는다. (\(a\)를 제외한 neighborhood에서 holo이면 \(a\)는 isolated singularity.)
:::

:::def Definition (removable singularity)
\(a\)를 \(f\)의 isolated singularity라 하자. \(f\)가 \(a\) 근처의 holomorphic function으로 extend되면 \(a\)를 **removable singularity**라 한다.
:::

:::ex Example

$$
f(z)=\frac{\sin z}{z}=1-\frac{z^2}{3!}+\frac{z^4}{5!}-\cdots
$$

이 series는 entire이므로 \(z=0\)은 removable이다.
:::

:::thm Theorem 10.20 (Riemann)
\(a\)가 \(f\)의 isolated singularity이고 \(\lim_{z\to a}(z-a)f(z)=0\)이라 하자. 그러면 \(a\)는 removable이다.
:::

:::proof
다음을 정의한다.

$$
h(z)=\begin{cases}(z-a)^2f(z), & z\ne a,\\ 0, & z=a.\end{cases}
$$

\(h\in H(D'(a;r))\)인 \(r>0\)가 있다. 또한

$$
\lim_{z\to a}\frac{h(z)-h(a)}{z-a}=\lim_{z\to a}(z-a)f(z)=0,
$$

이므로 \(h'(a)=0\)이고 \(h\in H(D(a;r))\)이다. Theorem 10.16에 의해 모든 \(z\in D(a;r)\)에서

$$
h(z)=\sum_{n=0}^{\infty}c_n(z-a)^n=\sum_{n=2}^{\infty}c_n(z-a)^n\quad(\because c_0=h(a)=0,\ c_1=h'(a)=0)
$$

$$
=(z-a)^2\sum_{n=2}^{\infty}c_n(z-a)^{n-2}=(z-a)^2\sum_{n=0}^{\infty}c_{n+2}(z-a)^n .
$$

따라서 \(z\in D'(a;r)\)에서 \(f(z)=\sum_{n=0}^{\infty}c_{n+2}(z-a)^n\)이다. 즉 \(f\)는 \(a\) 근처의 holomorphic function으로 extend된다. ∎
:::

:::note Remark (1)
\(f\)가 \(a\)에서 removable singularity를 갖는다 \(\iff\) \(f\)가 \(a\) 근처에서 holomorphically extend된다.
:::

:::thm Remark (2): isolated singularity \(a\)에 대해 다음은 동치이다
(a) \(f\)는 어떤 \(D'(a;r)\)에서 bounded이다.

(b) \(\lim_{z\to a}(z-a)f(z)=0\).

(c) \(f\)는 \(a\)에서 removable singularity를 갖는다.
:::

:::proof
(b) \(\Rightarrow\) (c): Riemann's theorem.

(c) \(\Rightarrow\) (a): \(f\)의 extension은 \(a\)에서 continuous이다. \(\varepsilon=1\)에 대해 \(\delta>0\)가 있어 \(0<|z-a|<\delta\)에서 \(|f(z)|\le1+|\tilde f(a)|\)이다.

(a) \(\Rightarrow\) (b): \(D'(a;r)\)에서 \(|f(z)|\le M\)인 \(M<\infty\)가 있으므로 \(|(z-a)f(z)|\le|z-a|\,M\to0\)이다. ∎
:::

:::fix 교정
노트의 (c) ⇒ (a)는 \(D'(a;r)\) 안의 점 \(z_0\)에서의 continuity만 써서 local bounded를 얻는다. \(a\) 근처에서 bounded임을 보이려면 확장한 function의 \(a\)에서의 continuity를 써야 한다.
:::

:::thm Theorem 10.21
\(a\)를 \(f\)의 non-removable isolated singularity라 하자. 그러면 다음 중 하나가 성립한다.

(1) **Pole of order \(m\):** 양의 정수 \(m\)과 \(c_1,\dots,c_m\in\mathbb C\), \(c_m\ne0\)이 있어

$$
f(z)=\underbrace{\sum_{k=1}^{m}\frac{c_k}{(z-a)^k}}_{\text{singular (principal) part}}+\;(\text{holomorphic near }a),
$$

즉 \(f(z)-\sum_{k=1}^m c_k(z-a)^{-k}\)는 \(a\)에서 removable singularity를 갖는다.

(2) **Casorati–Weierstrass:** \(D'(a;r)\subset\Omega\)인 모든 \(r>0\)에 대해 \(f(D'(a;r))\)는 \(\mathbb C\)에서 dense이다. 이때 \(a\)를 \(f\)의 **essential singularity**라 한다.

(2) \(\iff\) 각 \(w\)에 대해 \(f(z_n)\to w\)인 \(z_n\to a\)가 있다.
:::

:::proof
(2)가 성립하지 않는다고 하자. 그러면 \(D'(a;r)\subset\Omega\)이고 \(f(D'(a;r))\cap D(w;\delta)=\emptyset\)인 \(r>0\), \(\delta>0\), \(w\in\mathbb C\)가 있다. 즉

$$
|f(z)-w|\ge\delta\qquad\forall z\in D'(a;r).
$$

\(g(z)=\dfrac{1}{f(z)-w}\in H(D'(a;r))\)라 두자. \(|g|\le1/\delta\)이므로 Remark (2)에 의해 \(g\)는 \(a\)에서 removable singularity를 갖는다. \(g\)를 extend한다.

\(g(a)\ne0\)이라 하자. 그러면 더 작은 disc에서 \(|g(z)|\ge\frac12|g(a)|>0\), 즉 \(|f(z)-w|\le\dfrac{2}{|g(a)|}\)이다. 따라서 \(f\)는 \(a\) 근처에서 bounded이고 Riemann's theorem에 의해 \(a\)는 removable이 되어 contradiction이다.

그러므로 \(g(a)=0\)이고 \(g\not\equiv0\)이다. Theorem 10.18에 의해 \(g(z)=(z-a)^m h(z)\), \(h\in H(D(a;r))\), \(h(a)\ne0\)인 양의 정수 \(m\)이 유일하게 있다. 따라서

$$
f(z)-w=\frac{1}{(z-a)^m}\cdot\frac{1}{h(z)},
$$

여기서 \(1/h\)는 \(a\) 근처에서 holomorphic이므로 \(\dfrac{1}{h(z)}=\sum_{k=0}^{\infty}b_k(z-a)^k\)이다. 그러면

$$
f(z)=\sum_{k=0}^{\infty}b_k(z-a)^{k-m}+w=\sum_{k=0}^{m-1}\frac{b_k}{(z-a)^{m-k}}+\sum_{k=m+1}^{\infty}b_k(z-a)^{k-m}+w+b_m .
$$

\(c_k=b_{m-k}\) \((k=1,\dots,m)\)라 두면

$$
f(z)=\sum_{k=1}^{m}\frac{c_k}{(z-a)^k}+\sum_{k=m+1}^{\infty}b_k(z-a)^{k-m}+w+b_m,
$$

따라서 (1)이 성립한다. ∎
:::

:::fix 교정
노트는 \(g(a)\ne0\)인 경우의 contradiction을 "\(f\)가 continuous가 아니므로"라고 설명한다. 실제 contradiction은 \(f\)가 \(a\) 근처에서 bounded가 되어 \(a\)가 제거 가능 singularity가 된다는 것이다.
:::

:::note Remark
isolated singularity \(a\)에 대해: \(\lim_{z\to a}|f(z)|=\infty\) \(\iff\) removable도 (bounded도) essential도 아니다 \(\iff\) \(f\)는 \(a\)에서 **pole**을 갖는다.
:::

:::thm Theorem (Picard)
\(a\)가 \(f\)의 essential singularity이면, equation \(f(z)=w\)는 많아야 하나의 \(w\) 값을 제외하고 모든 작은 \(D'(a;r)\)에서 무한히 많은 해를 갖는다.
:::

:::ex Example: \(f(z)=e^{1/z}\)
\(z=0\)은 essential singularity이다.

$$
e^{1/z}=1+\underbrace{\sum_{n=1}^{\infty}\frac{1}{n!}\frac{1}{z^n}}_{\text{singular part}}\qquad(z\ne0).
$$

\(e^z=w\) \((w\ne0)\)의 해는 \(2\pi i\) 주기로 반복된다. 따라서 \(e^{1/z}=w\)는 \(z_k=1/(\operatorname{Log}w+2\pi ik)\)라는 무수히 많은 해를 가지며 이 해들은 \(0\)에 모인다. 예외는 \(w=0\) 하나다.
:::
