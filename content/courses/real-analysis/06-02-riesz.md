---
chapter: Chapter 6. Compact Operators (Brezis)
title: 6.2 Riesz's Lemma and Riesz's Theorem
---
:::thm Lemma 6.1 Riesz's lemma
Let \(E\) be a normed space and \(M\) a proper closed subspace \((M\ne E)\). For every \(\varepsilon\in(0,1)\) there is \(u\in E\) with

$$
\|u\|=1\qquad\text{and}\qquad\operatorname{dist}(u,M)=\inf_{m\in M}\|u-m\|\ge1-\varepsilon .
$$
:::

:::proof
Take \(v\notin M\). Since \(M\) is closed, \(d:=\operatorname{dist}(v,M)>0\) (for a set \(A\), \(\operatorname{dist}(x,A)=0\) iff \(x\in\bar A\)). Choose \(m_0\in M\) with

$$
d\le\|v-m_0\|\le\frac{d}{1-\varepsilon}\qquad(*)
$$

and let \(u=(v-m_0)/\|v-m_0\|\). For every \(m\in M\), since \(m_0+\|v-m_0\|\,m\in M\),

$$
\|u-m\|=\frac{\big\|v-(m_0+\|v-m_0\|\,m)\big\|}{\|v-m_0\|}\ge\frac{d}{\|v-m_0\|}\ge1-\varepsilon.\quad∎
$$
:::

:::thm 6.5 Riesz
If \(E\) is a normed space whose closed unit ball \(B_E\) is compact, then \(E\) is finite dimensional.
:::

:::proof
Suppose \(E\) is infinite dimensional. There are finite dimensional subspaces \(E_n\) with \(E_{n-1}\subset E_n\), \(E_{n-1}\ne E_n\). Each \(E_{n-1}\) is closed, so by Lemma 6.1 there are \(u_n\in E_n\) with

$$
\|u_n\|=1,\qquad\operatorname{dist}(u_n,E_{n-1})\ge\tfrac12\qquad(n=2,3,\dots).
$$

In particular \(\|u_n-u_m\|\ge\frac12\) for \(m<n\). So \(\{u_n\}\subset B_E\) has no convergent subsequence, which contradicts compactness. ∎
:::

:::fix 교정
노트는 "metric space에서 compact ⇔ 모든 bounded sequence가 convergent subsequence를 갖는다"고 적었다. 바른 말은 "compact ⇔ **그 집합 안의** 모든 sequence가 그 집합의 점으로 수렴하는 subsequence를 갖는다"이다. bounded 수열 조건은 \(\mathbb R^n\)에서의 이야기이며, 바로 이 정리가 무한 차원에서는 틀림을 보여 준다.
:::
