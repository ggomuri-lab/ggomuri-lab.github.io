---
chapter: Chapter 5. Dual Spaces (Luenberger)
title: 5.8 Minimum Norm Problems
---
:::thm Theorem 1 (p. 119)
Let \(x\) be an element of a real normed space \(X\), \(M\) a subspace, and \(d=\inf_{m\in M}\|x-m\|\) the distance from \(x\) to \(M\) (the **primal** minimization). Then

$$
d=\max\{\langle x^*,x\rangle:\ \|x^*\|\le1,\ x^*\in M^{\perp}\}
$$

(the **dual** maximization), where the maximum is attained for some \(x_0^*\in M^{\perp}\). If the infimum is attained at some \(m_0\in M\), then \(x_0^*\) is aligned with \(x-m_0\).
:::

:::proof Weak duality
For \(\varepsilon>0\) take \(m_\varepsilon\in M\) with \(\|x-m_\varepsilon\|\le d+\varepsilon\). For \(x^*\in M^{\perp}\), \(\|x^*\|\le1\),

$$
\langle x^*,x\rangle=\langle x^*,x-m_\varepsilon\rangle\le\|x^*\|\,\|x-m_\varepsilon\|\le d+\varepsilon .
$$

Hence \(\langle x^*,x\rangle\le d\).
:::

:::proof The maximum is attained
If \(d=0\), take \(x_0^*=0\). Let \(d>0\), so \(x\notin M\). On \(N=\operatorname{span}\{x,M\}\) define \(f(\alpha x+m)=\alpha d\). Then

$$
\|f\|=\sup\frac{|\alpha|\,d}{\|\alpha x+m\|}=\sup_{m\in M}\frac{d}{\|x+m\|}=\frac{d}{\inf_{m\in M}\|x+m\|}=1,
$$

since \(M\) is closed under scalar multiplication. Let \(x_0^*\) be a Hahn–Banach extension of \(f\). Then \(\|x_0^*\|=1\), \(x_0^*\in M^{\perp}\) and \(\langle x_0^*,x\rangle=d\). ∎
:::

:::proof Alignment
Let \(\|x-m_0\|=d\) and let \(x_0^*\in M^\perp\) be any maximizer, \(\|x_0^*\|=1\) when \(d>0\). Then

$$
\langle x_0^*,x-m_0\rangle=\langle x_0^*,x\rangle=d=\|x_0^*\|\,\|x-m_0\| .
$$

So \(x_0^*\) is aligned with \(x-m_0\).
:::

:::thm Corollary 1
Let \(x\notin\bar M\). A vector \(m_0\in M\) satisfies \(\|x-m_0\|\le\|x-m\|\) for all \(m\in M\) iff there is a nonzero \(x^*\in M^{\perp}\) aligned with \(x-m_0\).
:::

:::fix 교정
노트에는 \(x\notin\bar M\)이 없다. \(M\)이 dense이면 \(M^\perp=\{0\}\)이라 nonzero \(x^*\)가 없으므로, \(x\in M\)에서 \(m_0=x\)인 경우 (⇒)가 거짓이 된다.
:::

:::proof
(⇒) is Theorem 1, since \(d>0\). (⇐) Let \(x^*\in M^{\perp}\), \(\|x^*\|=1\), be aligned with \(x-m_0\). For \(m\in M\),

$$
\langle x^*,x\rangle=\langle x^*,x-m\rangle\le\|x-m\|,
$$

whereas \(\langle x^*,x\rangle=\langle x^*,x-m_0\rangle=\|x-m_0\|\). Hence \(\|x-m_0\|\le\|x-m\|\). ∎
:::

:::thm Theorem 2
Let \(M\) be a subspace of a real normed space \(X\), \(x^*\in X^*\), and \(d=\inf_{m^*\in M^{\perp}}\|x^*-m^*\|\). Then

$$
d=\min_{m^*\in M^{\perp}}\|x^*-m^*\|=\sup_{x\in M,\ \|x\|\le1}\langle x^*,x\rangle .
$$

The minimum is attained at some \(m_0^*\in M^{\perp}\). If the supremum is attained at some \(x_0\in M\), then \(x^*-m_0^*\) is aligned with \(x_0\).
:::

:::proof The inequality
Write \(\|x^*\|_M=\sup_{x\in M,\|x\|\le1}\langle x^*,x\rangle\). For \(m^*\in M^{\perp}\),

$$
\|x^*-m^*\|=\sup_{\|x\|\le1}\langle x^*-m^*,x\rangle\ge\sup_{x\in M,\ \|x\|\le1}\big(\langle x^*,x\rangle-\langle m^*,x\rangle\big)=\|x^*\|_M .
$$
:::

:::proof The minimizer
The restriction of \(x^*\) to \(M\) has norm \(\|x^*\|_M\). Let \(y^*\) be its Hahn–Banach extension, \(\|y^*\|=\|x^*\|_M\). Since \(x^*-y^*=0\) on \(M\), \(m_0^*:=x^*-y^*\in M^{\perp}\), and \(\|x^*-m_0^*\|=\|x^*\|_M\).
:::

:::proof Alignment
If \(x_0\in M\), \(\|x_0\|\le1\), attains the supremum and \(\|x^*\|_M>0\), then \(\|x_0\|=1\) and

$$
\langle x^*-m_0^*,x_0\rangle=\langle x^*,x_0\rangle=\|x^*\|_M=\|x^*-m_0^*\|\,\|x_0\| .
$$

If \(\|x^*\|_M=0\), then \(x^*-m_0^*=0\) and there is nothing to prove. ∎
:::

:::note Reflexive spaces
If \(X\) is reflexive, the minimum norm problem in \(X\) itself can be solved: the distance to a closed subspace is attained. The note leaves this as homework.
:::

:::proof 보충 풀이: existence in a reflexive space
Let \(M\) be closed. Apply Theorem 2 in the space \(X^*\) to the subspace \(U=M^{\perp}\) and the functional \(Jx\in X^{**}\). It gives a minimizer of \(\|Jx-m^{**}\|\) over \(m^{**}\in U^{\perp}\). By reflexivity \(m^{**}=Jm\), and \(m^{**}\in U^{\perp}\) means \(m\in{}^{\perp}(M^{\perp})=M\). Since \(J\) is an isometry, this \(m\) minimizes \(\|x-m\|\). ∎
:::
