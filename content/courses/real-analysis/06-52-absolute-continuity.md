---
chapter: Chapter 6. Complex Measures (Rudin)
title: 6.2 Variations and Absolute Continuity
---
:::def 6.6 Positive and negative variations
Let \(\mu\) be a real measure on \(\mathfrak M\) (a **signed measure**) and define

$$
\mu^+=\tfrac12(|\mu|+\mu),\qquad\mu^-=\tfrac12(|\mu|-\mu).
$$

\(\mu^+\) and \(\mu^-\) are positive measures, the **positive** and **negative variations** of \(\mu\). They are bounded by Theorem 6.4, and

$$
\mu=\mu^+-\mu^-,\qquad|\mu|=\mu^++\mu^-.
$$

The representation \(\mu=\mu^+-\mu^-\) is the **Jordan decomposition** of \(\mu\).
:::

:::fix 교정
노트는 \(\mu^+,\mu^-\)를 "positive measure, negative measure"라고 불렀는데, 둘 다 positive measure이고 이름은 positive variation, negative variation이다. 상계의 \(<\)는 \(\le\)이다.
:::

:::def 6.7 Absolute continuity and singularity
Let \(\mu\) be a positive measure and \(\lambda\) an arbitrary (positive or complex) measure on \(\mathfrak M\). \(\lambda\) is **absolutely continuous** with respect to \(\mu\), written \(\lambda\ll\mu\), if \(\mu(E)=0\) implies \(\lambda(E)=0\).

If there is \(A\in\mathfrak M\) with \(\lambda(E)=\lambda(A\cap E)\) for every \(E\in\mathfrak M\), we say that \(\lambda\) is **concentrated** on \(A\).

If \(\lambda_1,\lambda_2\) are concentrated on disjoint sets \(A,B\), they are **mutually singular**, written \(\lambda_1\perp\lambda_2\).
:::

:::fix 교정
노트는 mutually singular를 "즉 \(\lambda_1(B)=0=\lambda_2(A)\)"로 바꿔 썼다. complex measure에서는 \(\lambda_1(B)=0\)이어도 \(B\)의 부분집합에서 \(0\)이 아닐 수 있다. 정의는 concentrated 조건, 즉 \(B\)의 **모든** 가측 부분집합에서 \(\lambda_1=0\)이다.
:::

:::thm Proposition 6.8
Let \(\mu,\lambda,\lambda_1,\lambda_2\) be measures on \(\mathfrak M\), with \(\mu\) positive.

1. (a) If \(\lambda\) is concentrated on \(A\), so is \(|\lambda|\).
2. (b) If \(\lambda_1\perp\lambda_2\), then \(|\lambda_1|\perp|\lambda_2|\).
3. (c) If \(\lambda_1\perp\mu\) and \(\lambda_2\perp\mu\), then \(\lambda_1+\lambda_2\perp\mu\).
4. (d) If \(\lambda_1\ll\mu\) and \(\lambda_2\ll\mu\), then \(\lambda_1+\lambda_2\ll\mu\).
5. (e) If \(\lambda\ll\mu\), then \(|\lambda|\ll\mu\).
6. (f) If \(\lambda_1\ll\mu\) and \(\lambda_2\perp\mu\), then \(\lambda_1\perp\lambda_2\).
7. (g) If \(\lambda\ll\mu\) and \(\lambda\perp\mu\), then \(\lambda=0\).
:::

:::proof (a), (b)
(a) Let \(E\cap A=\emptyset\) and \(\{E_j\}\) be a partition of \(E\). Then \(\lambda(E_j)=\lambda(A\cap E_j)=0\), so \(|\lambda|(E)=0\). Hence \(|\lambda|(E)=|\lambda|(E\cap A)\).

(b) \(\lambda_1,\lambda_2\) are concentrated on disjoint \(A,B\). By (a), so are \(|\lambda_1|,|\lambda_2|\). ∎
:::

:::proof (c), (d), (e)
(c) There are disjoint \(A_1,B_1\) with \(\lambda_1\) concentrated on \(A_1\), \(\mu\) on \(B_1\), and similarly \(A_2,B_2\). Then \(\lambda_1+\lambda_2\) is concentrated on \(A=A_1\cup A_2\), \(\mu\) on \(B=B_1\cap B_2\), and \(A\cap B=\emptyset\).

(d) This is obvious.

(e) Let \(\mu(E)=0\) and \(\{E_j\}\) a partition of \(E\). Then \(\mu(E_j)=0\), so \(\lambda(E_j)=0\), so \(\sum|\lambda(E_j)|=0\). Hence \(|\lambda|(E)=0\). ∎
:::

:::proof (f), (g)
(f) Since \(\lambda_2\perp\mu\), there is \(A\) with \(\mu(A)=0\) on which \(\lambda_2\) is concentrated. Since \(\lambda_1\ll\mu\), \(\lambda_1(E)=0\) for every \(E\subset A\). So \(\lambda_1\) is concentrated on the complement of \(A\). Hence \(\lambda_1\perp\lambda_2\).

(g) By (f), \(\lambda\perp\lambda\): \(\lambda\) is concentrated on two disjoint sets \(A,B\). So \(\lambda(E)=\lambda(E\cap A)=\lambda(E\cap A\cap B)=0\). ∎
:::

:::fix 교정
노트의 (b)는 \(\lambda_1(A_i)=0\), \(\lambda_2(B_j)=0\)으로 첨자가 뒤바뀌어 있고, (c)와 (g)는 "\(\lambda(B)=0\)"만으로 결론지었다. 위처럼 concentration으로 바꿔 증명했다.
:::

:::thm Lemma 6.9
If \(\mu\) is a positive \(\sigma\)-finite measure on \(\mathfrak M\), there is \(w\in L^1(\mu)\) with \(0<w(x)<1\) for every \(x\in X\).
:::

:::proof
Write \(X=\bigcup_{n\ge1}E_n\) with disjoint \(E_n\), \(\mu(E_n)<\infty\). Put

$$
w_n(x)=\begin{cases}\dfrac{2^{-n}}{1+\mu(E_n)}, & x\in E_n,\\ 0, & x\in X\setminus E_n,\end{cases}
$$

and \(w=\sum_nw_n\). Each \(x\) lies in exactly one \(E_n\), so \(0<w(x)<1\). Moreover

$$
\int_Xw\,d\mu=\sum_n\frac{2^{-n}\mu(E_n)}{1+\mu(E_n)}\le1.\quad∎
$$
:::

:::fix 교정
노트는 \(E\in\mathfrak M\)을 분해한다고 시작했는데 분해할 것은 \(X\)이다. \(E_n\)을 disjoint로 잡아야 \(w<1\)이 바로 나오고, \(w\in L^1(\mu)\)도 확인해야 한다.
:::
