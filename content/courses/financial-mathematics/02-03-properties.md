---
chapter: Chapter 2. Conditional Expectation and Martingale
title: 2.2 Properties of the Conditional Expectation
---
:::thm 2.2.13 Independence lemma
Suppose \(Y_1,\dots,Y_L\) are independent of \(\mathcal G\), \(X_1,\dots,X_K\) are \(\mathcal G\)-measurable, and \(f\) is a bounded Borel function. Then

$$
\mathbb E\big[f(X_1,\dots,X_K,Y_1,\dots,Y_L)\mid\mathcal G\big]=g(X_1,\dots,X_K),
$$

where \(g(x_1,\dots,x_K)=\mathbb E\big[f(x_1,\dots,x_K,Y_1,\dots,Y_L)\big]\).
:::

:::fix 교정
노트는 "\(f\)가 존재한다"고 적었다. 이 lemma는 **임의의** bounded Borel \(f\)에 대해 \(g\)를 위와 같이 두면 등식이 성립한다는 주장이다.
:::

:::thm 2.2.16 Properties
Let \(X,Y\in L^1(\Omega)\) and \(\mathcal G\) a sub-\(\sigma\)-algebra of \(\mathcal F\).

1. (Linearity) \(\mathbb E[c_1X+c_2Y\mid\mathcal G]=c_1\mathbb E[X\mid\mathcal G]+c_2\mathbb E[Y\mid\mathcal G]\) for \(c_1,c_2\in\mathbb R\).
2. If \(XY\in L^1\) and \(X\) is \(\mathcal G\)-measurable, then \(\mathbb E[XY\mid\mathcal G]=X\,\mathbb E[Y\mid\mathcal G]\).
3. (Tower property) If \(\mathcal H\subset\mathcal G\) is a sub-\(\sigma\)-algebra, then \(\mathbb E\big[\mathbb E[X\mid\mathcal G]\mid\mathcal H\big]=\mathbb E[X\mid\mathcal H]\).
4. If \(X\) is independent of \(\mathcal G\), then \(\mathbb E[X\mid\mathcal G]=\mathbb E[X]\).
:::

:::proof 2. (sketch)
Let \(X=\mathbf 1_B\), \(B\in\mathcal G\). For \(A\in\mathcal G\),

$$
\int_AX\,\mathbb E[Y\mid\mathcal G]\,d\mathbb P=\int_{A\cap B}\mathbb E[Y\mid\mathcal G]\,d\mathbb P=\int_{A\cap B}Y\,d\mathbb P=\int_AXY\,d\mathbb P .
$$

\(X\,\mathbb E[Y\mid\mathcal G]\) is \(\mathcal G\)-measurable, so it is \(\mathbb E[XY\mid\mathcal G]\). The general case follows by linearity and approximation by simple functions.
:::

:::fix 교정
노트는 첫 줄을 \(X\,\mathbb E[Y\mid\mathcal G]=\int_A\cdots\)로, 마지막 줄을 \(\mathbb E[XY]\)로 적었다. 보여야 하는 것은 모든 \(A\in\mathcal G\)에서 \(\int_A\)가 같다는 것이고 마지막은 \(\mathbb E[XY\mathbf 1_A]\)이다.
:::

:::proof 3.
Let \(A\in\mathcal H\). Then

$$
\int_A\mathbb E\big[\mathbb E[X\mid\mathcal G]\mid\mathcal H\big]\,d\mathbb P=\int_A\mathbb E[X\mid\mathcal G]\,d\mathbb P .
$$

Since \(\mathcal H\subset\mathcal G\), we have \(A\in\mathcal G\), and

$$
\int_A\mathbb E[X\mid\mathcal H]\,d\mathbb P=\int_AX\,d\mathbb P=\int_A\mathbb E[X\mid\mathcal G]\,d\mathbb P .
$$

Both sides are \(\mathcal H\)-measurable with the same integrals over every \(A\in\mathcal H\). ∎
:::

:::proof 4. (sketch)
Let \(X=\mathbf 1_B\), \(B\in\sigma(X)\). For \(A\in\mathcal G\),

$$
\int_AX\,d\mathbb P=\mathbb P(A\cap B)=\mathbb P(A)\,\mathbb P(B)=\mathbb E[X]\,\mathbb P(A)=\int_A\mathbb E[X]\,d\mathbb P .
$$

Hence \(\mathbb E[X\mid\mathcal G]=\mathbb E[X]\). ∎
:::
