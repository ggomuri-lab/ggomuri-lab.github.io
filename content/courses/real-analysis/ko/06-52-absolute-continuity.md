:::def 6.6 Positive and negative variations
\(\mu\)를 \(\mathfrak M\) 위의 real measure(**signed measure**)라 하고 다음을 정의한다.

$$
\mu^+=\tfrac12(|\mu|+\mu),\qquad\mu^-=\tfrac12(|\mu|-\mu).
$$

\(\mu^+\)와 \(\mu^-\)는 positive measure이며 \(\mu\)의 **positive variation**, **negative variation**이다. Theorem 6.4에 의해 bounded이고

$$
\mu=\mu^+-\mu^-,\qquad|\mu|=\mu^++\mu^-.
$$

표현 \(\mu=\mu^+-\mu^-\)를 \(\mu\)의 **Jordan decomposition**이라 한다.
:::

:::fix 교정
노트는 \(\mu^+,\mu^-\)를 "positive measure, negative measure"라고 불렀는데, 둘 다 positive measure이고 이름은 positive variation, negative variation이다. 상계의 \(<\)는 \(\le\)이다.
:::

:::def 6.7 Absolute continuity and singularity
\(\mu\)를 positive measure, \(\lambda\)를 \(\mathfrak M\) 위의 임의의 (positive 또는 complex) measure라 하자. \(\mu(E)=0\)이면 \(\lambda(E)=0\)일 때 \(\lambda\)는 \(\mu\)에 대해 **absolutely continuous**라 하고 \(\lambda\ll\mu\)로 쓴다.

모든 \(E\in\mathfrak M\)에서 \(\lambda(E)=\lambda(A\cap E)\)인 \(A\in\mathfrak M\)이 있으면 \(\lambda\)는 \(A\)에 **concentrated**되었다고 한다.

\(\lambda_1,\lambda_2\)가 disjoint set \(A,B\)에 concentrated되면 **mutually singular**라 하고 \(\lambda_1\perp\lambda_2\)로 쓴다.
:::

:::fix 교정
노트는 mutually singular를 "즉 \(\lambda_1(B)=0=\lambda_2(A)\)"로 바꿔 썼다. complex measure에서는 \(\lambda_1(B)=0\)이어도 \(B\)의 부분집합에서 \(0\)이 아닐 수 있다. 정의는 concentrated 조건, 즉 \(B\)의 **모든** 가측 부분집합에서 \(\lambda_1=0\)이다.
:::

:::thm Proposition 6.8
\(\mu,\lambda,\lambda_1,\lambda_2\)를 \(\mathfrak M\) 위의 measure, \(\mu\)는 positive라 하자.

1. (a) \(\lambda\)가 \(A\)에 concentrated되면 \(|\lambda|\)도 그렇다.
2. (b) \(\lambda_1\perp\lambda_2\)이면 \(|\lambda_1|\perp|\lambda_2|\).
3. (c) \(\lambda_1\perp\mu\), \(\lambda_2\perp\mu\)이면 \(\lambda_1+\lambda_2\perp\mu\).
4. (d) \(\lambda_1\ll\mu\), \(\lambda_2\ll\mu\)이면 \(\lambda_1+\lambda_2\ll\mu\).
5. (e) \(\lambda\ll\mu\)이면 \(|\lambda|\ll\mu\).
6. (f) \(\lambda_1\ll\mu\), \(\lambda_2\perp\mu\)이면 \(\lambda_1\perp\lambda_2\).
7. (g) \(\lambda\ll\mu\)이고 \(\lambda\perp\mu\)이면 \(\lambda=0\).
:::

:::proof (a), (b)
(a) \(E\cap A=\emptyset\)이고 \(\{E_j\}\)가 \(E\)의 partition이라 하자. 그러면 \(\lambda(E_j)=\lambda(A\cap E_j)=0\)이므로 \(|\lambda|(E)=0\)이다. 따라서 \(|\lambda|(E)=|\lambda|(E\cap A)\).

(b) \(\lambda_1,\lambda_2\)는 disjoint한 \(A,B\)에 concentrated된다. (a)에 의해 \(|\lambda_1|,|\lambda_2|\)도 그렇다. ∎
:::

:::proof (c), (d), (e)
(c) \(\lambda_1\)이 \(A_1\)에, \(\mu\)가 \(B_1\)에 concentrated되는 disjoint한 \(A_1,B_1\)이 있고, 마찬가지로 \(A_2,B_2\)가 있다. 그러면 \(\lambda_1+\lambda_2\)는 \(A=A_1\cup A_2\)에, \(\mu\)는 \(B=B_1\cap B_2\)에 concentrated되고 \(A\cap B=\emptyset\)이다.

(d) 분명하다.

(e) \(\mu(E)=0\)이고 \(\{E_j\}\)가 \(E\)의 partition이라 하자. 그러면 \(\mu(E_j)=0\)이므로 \(\lambda(E_j)=0\), 따라서 \(\sum|\lambda(E_j)|=0\)이다. 그러므로 \(|\lambda|(E)=0\). ∎
:::

:::proof (f), (g)
(f) \(\lambda_2\perp\mu\)이므로 \(\mu(A)=0\)이고 \(\lambda_2\)가 concentrated되는 \(A\)가 있다. \(\lambda_1\ll\mu\)이므로 모든 \(E\subset A\)에서 \(\lambda_1(E)=0\)이다. 따라서 \(\lambda_1\)은 \(A\)의 complement에 concentrated된다. 그러므로 \(\lambda_1\perp\lambda_2\).

(g) (f)에 의해 \(\lambda\perp\lambda\): \(\lambda\)는 disjoint한 두 set \(A,B\)에 concentrated된다. 따라서 \(\lambda(E)=\lambda(E\cap A)=\lambda(E\cap A\cap B)=0\). ∎
:::

:::fix 교정
노트의 (b)는 \(\lambda_1(A_i)=0\), \(\lambda_2(B_j)=0\)으로 첨자가 뒤바뀌어 있고, (c)와 (g)는 "\(\lambda(B)=0\)"만으로 결론지었다. 위처럼 concentration으로 바꿔 증명했다.
:::

:::thm Lemma 6.9
\(\mu\)가 \(\mathfrak M\) 위의 positive \(\sigma\)-finite measure이면, 모든 \(x\in X\)에서 \(0<w(x)<1\)인 \(w\in L^1(\mu)\)가 있다.
:::

:::proof
\(\mu(E_n)<\infty\)인 disjoint한 \(E_n\)으로 \(X=\bigcup_{n\ge1}E_n\)이라 쓴다.

$$
w_n(x)=\begin{cases}\dfrac{2^{-n}}{1+\mu(E_n)}, & x\in E_n,\\ 0, & x\in X\setminus E_n,\end{cases}
$$

로 두고 \(w=\sum_nw_n\)이라 하자. 각 \(x\)는 정확히 하나의 \(E_n\)에 속하므로 \(0<w(x)<1\)이다. 또한

$$
\int_Xw\,d\mu=\sum_n\frac{2^{-n}\mu(E_n)}{1+\mu(E_n)}\le1.\quad∎
$$
:::

:::fix 교정
노트는 \(E\in\mathfrak M\)을 분해한다고 시작했는데 분해할 것은 \(X\)이다. \(E_n\)을 disjoint로 잡아야 \(w<1\)이 바로 나오고, \(w\in L^1(\mu)\)도 확인해야 한다.
:::
