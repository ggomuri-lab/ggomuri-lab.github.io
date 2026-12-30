---
chapter: Chapter 5. Examples of Banach Space Techniques
title: 5.2 Baire's Theorem and the Uniform Boundedness Principle
---
:::def Nowhere dense, first category
A set \(E\subset X\) is **nowhere dense** if \((\bar E)^{\circ}=\emptyset\), that is, \(\bar E\) contains no nonempty open subset of \(X\). \(X\) is of the **first category** if \(X\) is a countable union of nowhere dense sets.
:::

:::fix 교정
노트는 "no empty open subsets"라고 적었는데 nonempty open subset이다. first category의 정의도 "모든 countable union이 \(X\)"가 아니라 "\(X\)가 어떤 countable union으로 쓰인다"이다.
:::

:::thm 5.6 Baire's theorem
If \(X\) is a complete metric space, the intersection of every countable collection of dense open subsets of \(X\) is dense in \(X\). Equivalently, no nonempty complete metric space is of the first category.
:::

Baire's theorem gives the uniform boundedness principle and the open mapping theorem.

:::thm 5.8 Banach–Steinhaus
Let \(X\) be a Banach space, \(Y\) a normed linear space, and \(\{\Lambda_\alpha\}_{\alpha\in A}\) a collection of bounded linear maps of \(X\) into \(Y\). Then either

1. there is \(M<\infty\) with \(\|\Lambda_\alpha\|\le M\) for all \(\alpha\in A\), or
2. \(\sup_{\alpha\in A}\|\Lambda_\alpha x\|=\infty\) for all \(x\) in some dense \(G_\delta\) in \(X\) (a countable intersection of open sets).

In particular, if \(\sup_\alpha\|\Lambda_\alpha x\|<\infty\) for every \(x\in X\), then \(\sup_\alpha\|\Lambda_\alpha\|<\infty\).
:::

:::def 2.8 Semicontinuity
Let \(X\) be a topological space and \(f: X\to\mathbb R\) (Rudin, p. 37). \(f\) is **lower semicontinuous** if \(\{x:f(x)>\alpha\}\) is open for every \(\alpha\in\mathbb R\), and **upper semicontinuous** if \(\{x:f(x)<\alpha\}\) is open for every \(\alpha\). \(f\) is continuous iff it is both. The supremum of any collection of lower semicontinuous functions is lower semicontinuous, and the infimum of any collection of upper semicontinuous functions is upper semicontinuous.
:::

:::proof 5.8: the sets \(V_n\)
Put \(\varphi(x)=\sup_{\alpha}\|\Lambda_\alpha x\|\) and \(V_n=\{x\in X: \varphi(x)>n\}\), \(n=1,2,3,\dots\). Each \(x\mapsto\|\Lambda_\alpha x\|\) is continuous, being a composition of continuous functions, hence lower semicontinuous. So \(\varphi\) is lower semicontinuous and each \(V_n\) is open. There are two possibilities: some \(V_N\) is not dense, or every \(V_n\) is dense.
:::

:::proof 5.8: some \(V_N\) is not dense
There are \(x_0\in X\) and \(r>0\) with \(x_0+x\notin V_N\) whenever \(\|x\|\le r\), that is,

$$
\|\Lambda_\alpha(x_0+x)\|\le N\qquad(\alpha\in A,\ \|x\|\le r).
$$

Since \(x=(x_0+x)-x_0\),

$$
\|\Lambda_\alpha x\|\le\|\Lambda_\alpha(x_0+x)\|+\|\Lambda_\alpha x_0\|\le2N .
$$

Dividing by \(r\) and taking the supremum, \(\|\Lambda_\alpha\|\le 2N/r=:M\) for all \(\alpha\).
:::

:::proof 5.8: every \(V_n\) is dense
By Baire's theorem \(\bigcap_nV_n\) is a dense \(G_\delta\) in \(X\). For \(x\in\bigcap_nV_n\), \(\varphi(x)>n\) for every \(n\), so \(\sup_\alpha\|\Lambda_\alpha x\|=\infty\). ∎
:::

:::note
If the maps \(\Lambda_\alpha\) are not linear, they may be pointwise bounded without being uniformly bounded.
:::
