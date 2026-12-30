:::thm 2.2.13 Independence lemma
\(Y_1,\dots,Y_L\)이 \(\mathcal G\)와 independent, \(X_1,\dots,X_K\)가 \(\mathcal G\)-measurable이고 \(f\)가 bounded Borel function이라 하자. 그러면

$$
\mathbb E\big[f(X_1,\dots,X_K,Y_1,\dots,Y_L)\mid\mathcal G\big]=g(X_1,\dots,X_K),
$$

여기서 \(g(x_1,\dots,x_K)=\mathbb E\big[f(x_1,\dots,x_K,Y_1,\dots,Y_L)\big]\)이다.
:::

:::fix 교정
노트는 "\(f\)가 존재한다"고 적었다. 이 lemma는 **임의의** bounded Borel \(f\)에 대해 \(g\)를 위와 같이 두면 등식이 성립한다는 주장이다.
:::

:::thm 2.2.16 Properties
\(X,Y\in L^1(\Omega)\), \(\mathcal G\)를 \(\mathcal F\)의 sub-\(\sigma\)-algebra라 하자.

1. (Linearity) \(c_1,c_2\in\mathbb R\)에 대해 \(\mathbb E[c_1X+c_2Y\mid\mathcal G]=c_1\mathbb E[X\mid\mathcal G]+c_2\mathbb E[Y\mid\mathcal G]\).
2. \(XY\in L^1\)이고 \(X\)가 \(\mathcal G\)-measurable이면 \(\mathbb E[XY\mid\mathcal G]=X\,\mathbb E[Y\mid\mathcal G]\).
3. (Tower property) \(\mathcal H\subset\mathcal G\)가 sub-\(\sigma\)-algebra이면 \(\mathbb E\big[\mathbb E[X\mid\mathcal G]\mid\mathcal H\big]=\mathbb E[X\mid\mathcal H]\).
4. \(X\)가 \(\mathcal G\)와 independent이면 \(\mathbb E[X\mid\mathcal G]=\mathbb E[X]\).
:::

:::proof 2. (sketch)
\(X=\mathbf 1_B\), \(B\in\mathcal G\)라 하자. \(A\in\mathcal G\)에 대해

$$
\int_AX\,\mathbb E[Y\mid\mathcal G]\,d\mathbb P=\int_{A\cap B}\mathbb E[Y\mid\mathcal G]\,d\mathbb P=\int_{A\cap B}Y\,d\mathbb P=\int_AXY\,d\mathbb P .
$$

\(X\,\mathbb E[Y\mid\mathcal G]\)는 \(\mathcal G\)-measurable이므로 \(\mathbb E[XY\mid\mathcal G]\)이다. 일반적인 경우는 linearity와 simple function 근사로 얻는다.
:::

:::fix 교정
노트는 첫 줄을 \(X\,\mathbb E[Y\mid\mathcal G]=\int_A\cdots\)로, 마지막 줄을 \(\mathbb E[XY]\)로 적었다. 보여야 하는 것은 모든 \(A\in\mathcal G\)에서 \(\int_A\)가 같다는 것이고 마지막은 \(\mathbb E[XY\mathbf 1_A]\)이다.
:::

:::proof 3.
\(A\in\mathcal H\)라 하자. 그러면

$$
\int_A\mathbb E\big[\mathbb E[X\mid\mathcal G]\mid\mathcal H\big]\,d\mathbb P=\int_A\mathbb E[X\mid\mathcal G]\,d\mathbb P .
$$

\(\mathcal H\subset\mathcal G\)이므로 \(A\in\mathcal G\)이고

$$
\int_A\mathbb E[X\mid\mathcal H]\,d\mathbb P=\int_AX\,d\mathbb P=\int_A\mathbb E[X\mid\mathcal G]\,d\mathbb P .
$$

양쪽 모두 \(\mathcal H\)-measurable이고 모든 \(A\in\mathcal H\)에서 적분이 같다. ∎
:::

:::proof 4. (sketch)
\(X=\mathbf 1_B\), \(B\in\sigma(X)\)라 하자. \(A\in\mathcal G\)에 대해

$$
\int_AX\,d\mathbb P=\mathbb P(A\cap B)=\mathbb P(A)\,\mathbb P(B)=\mathbb E[X]\,\mathbb P(A)=\int_A\mathbb E[X]\,d\mathbb P .
$$

따라서 \(\mathbb E[X\mid\mathcal G]=\mathbb E[X]\)이다. ∎
:::
