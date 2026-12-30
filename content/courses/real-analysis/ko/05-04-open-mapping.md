:::thm 5.9 Open mapping theorem
\(U\)와 \(V\)를 Banach space \(X\)와 \(Y\)의 open unit ball이라 하자. \(X\)에서 \(Y\) **위로의(onto)** 모든 bounded linear map \(\Lambda\)에 대해 다음을 만족하는 \(\delta>0\)가 있다.

$$
\Lambda(U)\supset\delta V=\{y\in Y: \|y\|<\delta\}.
$$
:::

:::proof Consequence: images of open sets are open
\(G\subset X\)를 open, \(y_0\in\Lambda(G)\), \(y_0=\Lambda x_0\) (\(x_0\in G\))라 하자. \(x_0+rU\subset G\)인 \(r>0\)가 있다. 따라서

$$
y_0+\delta rV\subset y_0+\Lambda(rU)\subset\Lambda(G).
$$

즉 \(y_0\)는 \(\Lambda(G)\)의 interior point이다. ∎
:::

:::fix 교정
노트는 \(\Lambda(B_X(0;r))\supset\delta B_Y(0;r)\)를 쓴 뒤 \(B_Y(y_0;r)\subset\Lambda(G)\)라고 결론지었다. 반지름은 \(\delta r\)이다.
:::

:::proof Step 1. Baire
\(\Lambda\)가 onto이므로 모든 \(y\in Y\)는 어떤 \(x\)에 대해 \(\Lambda x\)이고, 어떤 정수 \(k\)에 대해 \(\|x\|<k\)이다. 따라서

$$
Y=\bigcup_{k=1}^{\infty}\Lambda(kU).
$$

\(Y\)가 complete이므로 Baire 정리에 의해 어떤 \(\Lambda(kU)\)의 closure가 nonempty open set \(W\)를 포함한다. \(y_0\in W\)와, \(\|y\|<\eta\)이면 \(y_0+y\in W\)인 \(\eta>0\)를 택한다. 이런 \(y\)에 대해 \(kU\) 안의 수열 \(x_i',x_i''\)가 있어

$$
\Lambda x_i'\to y_0,\qquad\Lambda x_i''\to y_0+y .
$$

\(x_i=x_i''-x_i'\)로 두면 \(\|x_i\|<2k\), \(\Lambda x_i\to y\)이다.
:::

:::proof Step 2. scaling
\(\delta=\eta/2k\)라 하자. 모든 \(y\in Y\)와 \(\varepsilon>0\)에 대해 다음을 만족하는 \(x\in X\)가 있음을 보인다.

$$
\|x\|\le\delta^{-1}\|y\|\quad\text{and}\quad\|y-\Lambda x\|<\varepsilon .
$$

\(y=0\)이면 \(x=0\)으로 한다. \(y\ne0\), \(c>1\)이라 하자. \(\eta y/(c\|y\|)\)의 norm은 \(\eta\)보다 작으므로, Step 1과 linearity에 의해 \(\|z\|<2kc\|y\|/\eta=c\,\delta^{-1}\|y\|\)이고 \(\Lambda z\)가 \(y\)에 원하는 만큼 가까운 \(z\)가 있다. \(x=z/c\)로 둔다. 그러면 \(\|x\|\le\delta^{-1}\|y\|\)이고

$$
\|y-\Lambda x\|\le\|y-\Lambda z\|+\Big(1-\frac1c\Big)\|\Lambda z\| ,
$$

\(c\)가 \(1\)에 가깝고 \(\Lambda z\)가 \(y\)에 가까우면 이 값은 \(\varepsilon\)보다 작다.
:::

:::fix 교정
노트는 \(\|x\|<\frac{2k}{\eta}c\|y\|\)인 \(x\)를 얻은 뒤 "\(c\to1\)"로 두었다. \(x\)가 \(c\)에 따라 달라지므로 그대로는 극한을 취할 수 없다. 위처럼 \(x\)를 \(1/c\)배 해서 고친다.
:::

:::proof Step 3. successive approximation
\(y\in\delta V\), \(\varepsilon>0\)라 하자. Step 2에 의해 \(\|x_1\|<1\), \(\|y-\Lambda x_1\|<\frac12\delta\varepsilon\)인 \(x_1\)이 있다. \(x_1,\dots,x_n\)을 다음이 되도록 택했다고 하자.

$$
\|y-\Lambda x_1-\dots-\Lambda x_n\|<2^{-n}\delta\varepsilon .
$$

좌변의 vector에 Step 2를 적용하면 \(\|x_{n+1}\|<2^{-n}\varepsilon\)이고 \(n+1\)에서 같은 식이 성립하는 \(x_{n+1}\)을 얻는다. \(s_n=x_1+\dots+x_n\)이라 하자. \(\{s_n\}\)은 Cauchy sequence이고 \(X\)가 complete이므로 \(s_n\to x\)이다. 또한

$$
\|x\|\le\|x_1\|+\sum_{n=2}^{\infty}\|x_n\|<1+\varepsilon .
$$

\(\Lambda\)가 continuous이므로 \(\Lambda s_n\to\Lambda x\)이고 \(\Lambda s_n\to y\)이다. 따라서 \(\Lambda x=y\).
:::

:::proof Step 4. conclusion
\(\Lambda((1+\varepsilon)U)\supset\delta V\)를 보였다. 즉

$$
\Lambda(U)\supset\frac{\delta}{1+\varepsilon}V\qquad(\varepsilon>0).
$$

\(\varepsilon>0\)에 대한 우변의 합집합은 \(\delta V\)이다: \(\|y\|<\delta\)이면 어떤 \(\varepsilon>0\)에 대해 \(\|y\|<\delta/(1+\varepsilon)\)이다. 따라서 \(\Lambda(U)\supset\delta V\). ∎
:::
