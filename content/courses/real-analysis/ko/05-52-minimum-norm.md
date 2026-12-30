:::thm Theorem 1 (p. 119)
\(x\)를 real normed space \(X\)의 원소, \(M\)을 subspace, \(d=\inf_{m\in M}\|x-m\|\)를 \(x\)에서 \(M\)까지의 거리라 하자(**primal** 최소화). 그러면

$$
d=\max\{\langle x^*,x\rangle:\ \|x^*\|\le1,\ x^*\in M^{\perp}\}
$$

(**dual** 최대화)이고, 최댓값은 어떤 \(x_0^*\in M^{\perp}\)에서 attain된다. infimum이 어떤 \(m_0\in M\)에서 attain되면 \(x_0^*\)는 \(x-m_0\)에 aligned된다.
:::

:::proof Weak duality
\(\varepsilon>0\)에 대해 \(\|x-m_\varepsilon\|\le d+\varepsilon\)인 \(m_\varepsilon\in M\)을 택한다. \(x^*\in M^{\perp}\), \(\|x^*\|\le1\)이면

$$
\langle x^*,x\rangle=\langle x^*,x-m_\varepsilon\rangle\le\|x^*\|\,\|x-m_\varepsilon\|\le d+\varepsilon .
$$

따라서 \(\langle x^*,x\rangle\le d\).
:::

:::proof The maximum is attained
\(d=0\)이면 \(x_0^*=0\)으로 한다. \(d>0\)이면 \(x\notin M\)이다. \(N=\operatorname{span}\{x,M\}\)에서 \(f(\alpha x+m)=\alpha d\)로 정의한다. 그러면

$$
\|f\|=\sup\frac{|\alpha|\,d}{\|\alpha x+m\|}=\sup_{m\in M}\frac{d}{\|x+m\|}=\frac{d}{\inf_{m\in M}\|x+m\|}=1,
$$

(\(M\)이 scalar 곱에 닫혀 있으므로). \(x_0^*\)를 \(f\)의 Hahn–Banach extension이라 하면 \(\|x_0^*\|=1\), \(x_0^*\in M^{\perp}\), \(\langle x_0^*,x\rangle=d\)이다. ∎
:::

:::proof Alignment
\(\|x-m_0\|=d\)이고 \(x_0^*\in M^\perp\)를 임의의 maximizer(\(d>0\)이면 \(\|x_0^*\|=1\))라 하자. 그러면

$$
\langle x_0^*,x-m_0\rangle=\langle x_0^*,x\rangle=d=\|x_0^*\|\,\|x-m_0\| .
$$

즉 \(x_0^*\)는 \(x-m_0\)에 aligned된다.
:::

:::thm Corollary 1
\(x\notin\bar M\)이라 하자. \(m_0\in M\)이 모든 \(m\in M\)에서 \(\|x-m_0\|\le\|x-m\|\)일 필요충분조건은 \(x-m_0\)에 aligned된 nonzero \(x^*\in M^{\perp}\)가 있는 것이다.
:::

:::fix 교정
노트에는 \(x\notin\bar M\)이 없다. \(M\)이 dense이면 \(M^\perp=\{0\}\)이라 nonzero \(x^*\)가 없으므로, \(x\in M\)에서 \(m_0=x\)인 경우 (⇒)가 거짓이 된다.
:::

:::proof
(⇒)는 \(d>0\)이므로 Theorem 1이다. (⇐) \(x^*\in M^{\perp}\), \(\|x^*\|=1\)이 \(x-m_0\)에 aligned라 하자. \(m\in M\)에 대해

$$
\langle x^*,x\rangle=\langle x^*,x-m\rangle\le\|x-m\|,
$$

한편 \(\langle x^*,x\rangle=\langle x^*,x-m_0\rangle=\|x-m_0\|\)이다. 따라서 \(\|x-m_0\|\le\|x-m\|\). ∎
:::

:::thm Theorem 2
\(M\)을 real normed space \(X\)의 subspace, \(x^*\in X^*\), \(d=\inf_{m^*\in M^{\perp}}\|x^*-m^*\|\)라 하자. 그러면

$$
d=\min_{m^*\in M^{\perp}}\|x^*-m^*\|=\sup_{x\in M,\ \|x\|\le1}\langle x^*,x\rangle .
$$

최솟값은 어떤 \(m_0^*\in M^{\perp}\)에서 attain된다. supremum이 어떤 \(x_0\in M\)에서 attain되면 \(x^*-m_0^*\)는 \(x_0\)에 aligned된다.
:::

:::proof The inequality
\(\|x^*\|_M=\sup_{x\in M,\|x\|\le1}\langle x^*,x\rangle\)로 쓰자. \(m^*\in M^{\perp}\)이면

$$
\|x^*-m^*\|=\sup_{\|x\|\le1}\langle x^*-m^*,x\rangle\ge\sup_{x\in M,\ \|x\|\le1}\big(\langle x^*,x\rangle-\langle m^*,x\rangle\big)=\|x^*\|_M .
$$
:::

:::proof The minimizer
\(x^*\)의 \(M\)에의 restriction의 norm은 \(\|x^*\|_M\)이다. \(y^*\)를 그 Hahn–Banach extension, \(\|y^*\|=\|x^*\|_M\)이라 하자. \(M\)에서 \(x^*-y^*=0\)이므로 \(m_0^*:=x^*-y^*\in M^{\perp}\)이고 \(\|x^*-m_0^*\|=\|x^*\|_M\)이다.
:::

:::proof Alignment
\(x_0\in M\), \(\|x_0\|\le1\)이 supremum을 attain하고 \(\|x^*\|_M>0\)이면 \(\|x_0\|=1\)이고

$$
\langle x^*-m_0^*,x_0\rangle=\langle x^*,x_0\rangle=\|x^*\|_M=\|x^*-m_0^*\|\,\|x_0\| .
$$

\(\|x^*\|_M=0\)이면 \(x^*-m_0^*=0\)이므로 증명할 것이 없다. ∎
:::

:::note Reflexive spaces
\(X\)가 reflexive이면 \(X\) 자체의 minimum norm problem을 풀 수 있다: closed subspace까지의 거리는 attain된다. 노트에서는 숙제로 남겼다.
:::

:::proof 보충 풀이: existence in a reflexive space
\(M\)이 closed라 하자. space \(X^*\)에서 subspace \(U=M^{\perp}\)와 functional \(Jx\in X^{**}\)에 Theorem 2를 적용하면, \(m^{**}\in U^{\perp}\)에 대한 \(\|Jx-m^{**}\|\)의 minimizer를 얻는다. reflexivity에 의해 \(m^{**}=Jm\)이고, \(m^{**}\in U^{\perp}\)는 \(m\in{}^{\perp}(M^{\perp})=M\)을 뜻한다. \(J\)가 isometry이므로 이 \(m\)이 \(\|x-m\|\)을 최소로 한다. ∎
:::
