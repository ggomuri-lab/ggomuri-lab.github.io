:::def 10.5 Power series
\(a\in\mathbb C\)를 고정하자. power series는 다음이다.

$$
\sum_{n=0}^{\infty}c_n(z-a)^n,\qquad z\in\mathbb C. \tag{*}
$$
:::

## 기본 성질

:::thm (1) Radius of convergence
다음을 만족하는 \(R\in[0,\infty]\)가 유일하게 존재한다.

(i) \(R>0\)이면 모든 \(r\in(0,R)\)에 대해 series는 \(\bar D(a;r)\)에서 absolutely, uniformly converge한다.

(ii) series는 \(\mathbb C\setminus\bar D(a;R)\)에서 diverge한다.

\(R\)을 **radius of convergence**라 한다.
:::

:::fix 교정
노트의 (ii)에는 \(\mathbb C\setminus\bar D(a;r)\)로 적혀 있다. divergence region은 radius \(R\)의 closed disc 바깥이다.
:::

:::proof Root test (Hadamard formula)
series는 다음일 때 converge한다.

$$
\limsup_{n\to\infty}\big|c_n(z-a)^n\big|^{1/n}<1
\;\Longrightarrow\;
|z-a|\,\limsup_{n\to\infty}|c_n|^{1/n}<1
\;\Longrightarrow\;
|z-a|<\frac{1}{\limsup_{n\to\infty}|c_n|^{1/n}}=R .
$$

이것이 **Hadamard formula**이다.
:::

:::fix 교정
노트에는 absolute value 기호가 생략돼 있다. \(c_n\)과 \(z-a\)는 complex number이므로 \(|c_n|\), \(|z-a|\)로 적어야 inequality가 성립한다.
:::

:::thm (2) Term-by-term differentiation
\(z\in D(a;R)\)에서 \(f(z)=\sum_{n=0}^\infty c_n(z-a)^n\)이면

$$
f'(z)=\sum_{n=1}^{\infty}nc_n(z-a)^{n-1},\qquad z\in D(a;R)
$$

(term-by-term differentiation, \(\because\) series가 uniformly converge한다).
:::

:::proof \(f'\)의 radius of convergence는 같다
\(f'(z)=\sum_{n=0}^{\infty}(n+1)c_{n+1}(z-a)^n\)으로 쓰자. root test에 의해

$$
\limsup_{n\to\infty}\big|(n+1)c_{n+1}(z-a)^n\big|^{1/n}
=|z-a|\,\limsup_{n\to\infty}\big|(n+1)c_{n+1}\big|^{1/n}<1,
$$

따라서

$$
|z-a|<\frac{1}{\limsup\limits_{n\to\infty}\big|(n+1)c_{n+1}\big|^{1/n}}
=\frac{1}{\limsup\limits_{n\to\infty}|c_{n+1}|^{1/n}}=R,
$$

\(\lim_{n\to\infty}(n+1)^{1/n}=1\)이기 때문이다. 그러므로 \(f'\)는 \(f\)와 같은 radius of convergence를 갖는다. ∎
:::

:::thm (3) Higher derivatives와 coefficient의 유일성
(2)의 \(f\)와 \(k=1,2,3,\dots\)에 대해

$$
f^{(k)}(z)=\sum_{n=k}^{\infty}n(n-1)\cdots(n-k+1)\,c_n(z-a)^{n-k},\qquad z\in D(a;R).
$$

특히

$$
c_k=\frac{f^{(k)}(a)}{k!},\qquad k=0,1,2,\dots,
$$

따라서 각 \(a\in\Omega\)에 대해 \((*)\)를 만족하는 sequence \(\{c_n\}\)은 **유일**하다.
:::
