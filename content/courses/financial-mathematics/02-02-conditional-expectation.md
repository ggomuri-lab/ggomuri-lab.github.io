---
chapter: Chapter 2. Conditional Expectation and Martingale
title: 2.2 Conditional Expectation
---
For a random variable \(Y\) on a discrete space \(\Omega\),

$$
\mathbb E[Y]=\sum_{\omega\in\Omega}Y(\omega)\,\mathbb P(\{\omega\}).
$$

For two discrete random variables \(X,Y\), the conditional expectation of \(Y\) given \(\{X=x\}\) is

$$
\mathbb E[Y\mid X=x]:=\sum_yy\,\mathbb P(Y=y\mid X=x)=\sum_yy\,\frac{\mathbb P(Y=y,\,X=x)}{\mathbb P(X=x)}.
$$

If \((X,Y)\) has a joint density \(f(x,y)\) and \(f_X\) is the density of \(X\), then

$$
\mathbb E[Y\mid X=x]=\int y\,\frac{f(x,y)}{f_X(x)}\,dy .
$$

:::def 2.2.1 Conditioning on an event
If \(\mathbb P(A)>0\) and \(\mathbb E[Y\mathbf 1_A]\) is well defined, the conditional expectation of \(Y\) given \(A\) is

$$
\mathbb E[Y\mid A]:=\frac{\mathbb E[Y\mathbf 1_A]}{\mathbb P(A)}.
$$
:::

:::def 2.2.4 Conditioning on a finite partition
Let \(\{A_i\}_{i=1}^{k}\) be a partition of \(\Omega\) with \(\mathbb P(A_i)>0\), \(\mathcal G=\sigma(\{A_1,\dots,A_k\})\), and \(\mathbb E|Y|<\infty\). Then

$$
\mathbb E[Y\mid\mathcal G](\omega):=\sum_{i=1}^{k}\mathbb E[Y\mid A_i]\,\mathbf 1_{A_i}(\omega).
$$

Note that the conditional expectation is again a random variable.
:::

:::def 2.2.6 Conditioning on a random variable
Let \(X: \Omega\to\{c_1,\dots,c_k\}\) be discrete. Then \(\sigma(X)=\sigma(\{X=c_i:i=1,\dots,k\})\), and

$$
\mathbb E[Y\mid X]:=\mathbb E[Y\mid\sigma(X)].
$$

\(\mathbb E[Y\mid X]\) depends on the value of \(X\).
:::

:::note Measurability and information
- \(X\) is \(\mathcal G\)-measurable: the information in \(\mathcal G\) is enough to determine the value of \(X\).
- \(X\) is independent of \(\mathcal G\): the information in \(\mathcal G\) tells nothing about the value of \(X\).
- In between, \(X\) cannot be known exactly, but \(\mathcal G\) can be used to estimate it. That estimate is the expected value of \(X\) given \(\mathcal G\).
:::

:::def 2.2.8 Conditional expectation
Let \(\mathcal G\) be a sub-\(\sigma\)-field of \(\mathcal F\) and \(Y\in L^1(\Omega)\). A random variable \(Z\) is the **conditional expectation of \(Y\) given \(\mathcal G\)**, written \(\mathbb E[Y\mid\mathcal G]\), if

1. \(Z\) is \(\mathcal G\)-measurable,
2. \(\mathbb E[Y\mathbf 1_A]=\mathbb E[Z\mathbf 1_A]\) for all \(A\in\mathcal G\).
:::

:::thm 2.2.9 Existence and uniqueness
If \(Y\in L^1(\Omega)\), there is a random variable \(Z=\mathbb E[Y\mid\mathcal G]\) satisfying 1 and 2, and \(Z\) is unique (a.s.).
:::

:::ex Independent case
\(Y\) is independent of \(\mathcal G\) if \(\mathbb P(A\cap B)=\mathbb P(A)\,\mathbb P(B)\) for all \(A\in\sigma(Y)\), \(B\in\mathcal G\). Show that then \(\mathbb E[Y\mid\mathcal G]=\mathbb E[Y]\).
:::

:::proof
The constant \(\mathbb E[Y]\) is \(\mathcal G\)-measurable, and for \(A\in\mathcal G\),

$$
\mathbb E[Y\mathbf 1_A]=\mathbb E[\mathbf 1_A]\,\mathbb E[Y]=\mathbb E\big[\mathbb E[Y]\,\mathbf 1_A\big].
$$

So \(\mathbb E[Y]\) satisfies both conditions of 2.2.8. ∎
:::
