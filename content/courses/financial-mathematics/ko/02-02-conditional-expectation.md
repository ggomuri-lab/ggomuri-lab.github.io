discrete space \(\Omega\) 위의 random variable \(Y\)에 대해

$$
\mathbb E[Y]=\sum_{\omega\in\Omega}Y(\omega)\,\mathbb P(\{\omega\}).
$$

두 discrete random variable \(X,Y\)에서 \(\{X=x\}\)가 주어졌을 때 \(Y\)의 conditional expectation은

$$
\mathbb E[Y\mid X=x]:=\sum_yy\,\mathbb P(Y=y\mid X=x)=\sum_yy\,\frac{\mathbb P(Y=y,\,X=x)}{\mathbb P(X=x)}.
$$

\((X,Y)\)가 joint density \(f(x,y)\)를 갖고 \(f_X\)가 \(X\)의 density이면

$$
\mathbb E[Y\mid X=x]=\int y\,\frac{f(x,y)}{f_X(x)}\,dy .
$$

:::def 2.2.1 Conditioning on an event
\(\mathbb P(A)>0\)이고 \(\mathbb E[Y\mathbf 1_A]\)가 well defined이면, \(A\)가 주어졌을 때 \(Y\)의 conditional expectation은

$$
\mathbb E[Y\mid A]:=\frac{\mathbb E[Y\mathbf 1_A]}{\mathbb P(A)}.
$$
:::

:::def 2.2.4 Conditioning on a finite partition
\(\{A_i\}_{i=1}^{k}\)를 \(\mathbb P(A_i)>0\)인 \(\Omega\)의 partition, \(\mathcal G=\sigma(\{A_1,\dots,A_k\})\), \(\mathbb E|Y|<\infty\)라 하자. 그러면

$$
\mathbb E[Y\mid\mathcal G](\omega):=\sum_{i=1}^{k}\mathbb E[Y\mid A_i]\,\mathbf 1_{A_i}(\omega).
$$

conditional expectation은 다시 random variable이라는 점에 주의한다.
:::

:::def 2.2.6 Conditioning on a random variable
\(X: \Omega\to\{c_1,\dots,c_k\}\)를 discrete라 하자. 그러면 \(\sigma(X)=\sigma(\{X=c_i:i=1,\dots,k\})\)이고

$$
\mathbb E[Y\mid X]:=\mathbb E[Y\mid\sigma(X)].
$$

\(\mathbb E[Y\mid X]\)는 \(X\)의 값에 의존한다.
:::

:::note Measurability and information
- \(X\)가 \(\mathcal G\)-measurable: \(\mathcal G\) 안의 정보는 \(X\)의 값을 정하는 데 충분하다.
- \(X\)가 \(\mathcal G\)와 independent: \(\mathcal G\) 안의 정보로는 \(X\)의 값을 정할 수 없다.
- 중간인 경우에는 \(X\)를 정확히 알 수 없지만 \(\mathcal G\)를 이용해 추측할 수 있다. 그 추측이 \(\mathcal G\)가 주어졌을 때 \(X\)의 기댓값이다.
:::

:::def 2.2.8 Conditional expectation
\(\mathcal G\)를 \(\mathcal F\)의 sub-\(\sigma\)-field, \(Y\in L^1(\Omega)\)라 하자. random variable \(Z\)가 다음을 만족하면 **\(\mathcal G\)가 주어졌을 때 \(Y\)의 conditional expectation**이라 하고 \(\mathbb E[Y\mid\mathcal G]\)로 쓴다.

1. \(Z\)는 \(\mathcal G\)-measurable,
2. 모든 \(A\in\mathcal G\)에서 \(\mathbb E[Y\mathbf 1_A]=\mathbb E[Z\mathbf 1_A]\).
:::

:::thm 2.2.9 Existence and uniqueness
\(Y\in L^1(\Omega)\)이면 1과 2를 만족하는 random variable \(Z=\mathbb E[Y\mid\mathcal G]\)가 있고, \(Z\)는 (a.s.) 유일하다.
:::

:::ex Independent case
모든 \(A\in\sigma(Y)\), \(B\in\mathcal G\)에서 \(\mathbb P(A\cap B)=\mathbb P(A)\,\mathbb P(B)\)이면 \(Y\)는 \(\mathcal G\)와 independent이다. 이때 \(\mathbb E[Y\mid\mathcal G]=\mathbb E[Y]\)임을 보여라.
:::

:::proof
상수 \(\mathbb E[Y]\)는 \(\mathcal G\)-measurable이고, \(A\in\mathcal G\)에 대해

$$
\mathbb E[Y\mathbf 1_A]=\mathbb E[\mathbf 1_A]\,\mathbb E[Y]=\mathbb E\big[\mathbb E[Y]\,\mathbf 1_A\big].
$$

따라서 \(\mathbb E[Y]\)는 2.2.8의 두 조건을 만족한다. ∎
:::
