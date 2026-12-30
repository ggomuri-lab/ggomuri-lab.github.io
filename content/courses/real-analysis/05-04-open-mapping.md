---
chapter: Chapter 5. Examples of Banach Space Techniques
title: 5.3 The Open Mapping Theorem
---
:::thm 5.9 Open mapping theorem
Let \(U\) and \(V\) be the open unit balls of the Banach spaces \(X\) and \(Y\). To every bounded linear map \(\Lambda\) of \(X\) **onto** \(Y\) there is \(\delta>0\) with

$$
\Lambda(U)\supset\delta V=\{y\in Y: \|y\|<\delta\}.
$$
:::

:::proof Consequence: images of open sets are open
Let \(G\subset X\) be open and \(y_0\in\Lambda(G)\), \(y_0=\Lambda x_0\) with \(x_0\in G\). There is \(r>0\) with \(x_0+rU\subset G\). Hence

$$
y_0+\delta rV\subset y_0+\Lambda(rU)\subset\Lambda(G).
$$

So \(y_0\) is an interior point of \(\Lambda(G)\). ∎
:::

:::fix 교정
노트는 \(\Lambda(B_X(0;r))\supset\delta B_Y(0;r)\)를 쓴 뒤 \(B_Y(y_0;r)\subset\Lambda(G)\)라고 결론지었다. 반지름은 \(\delta r\)이다.
:::

:::proof Step 1. Baire
Since \(\Lambda\) is onto, every \(y\in Y\) is \(\Lambda x\) for some \(x\), and \(\|x\|<k\) for some integer \(k\). Hence

$$
Y=\bigcup_{k=1}^{\infty}\Lambda(kU).
$$

\(Y\) is complete, so by Baire's theorem the closure of some \(\Lambda(kU)\) contains a nonempty open set \(W\). Choose \(y_0\in W\) and \(\eta>0\) with \(y_0+y\in W\) if \(\|y\|<\eta\). For such \(y\) there are sequences \(x_i',x_i''\) in \(kU\) with

$$
\Lambda x_i'\to y_0,\qquad\Lambda x_i''\to y_0+y .
$$

With \(x_i=x_i''-x_i'\) we have \(\|x_i\|<2k\) and \(\Lambda x_i\to y\).
:::

:::proof Step 2. scaling
Let \(\delta=\eta/2k\). We show: to each \(y\in Y\) and \(\varepsilon>0\) there is \(x\in X\) with

$$
\|x\|\le\delta^{-1}\|y\|\quad\text{and}\quad\|y-\Lambda x\|<\varepsilon .
$$

For \(y=0\) take \(x=0\). Let \(y\ne0\) and \(c>1\). The vector \(\eta y/(c\|y\|)\) has norm less than \(\eta\), so by Step 1 and linearity there are \(z\) with \(\|z\|<2kc\|y\|/\eta=c\,\delta^{-1}\|y\|\) and \(\Lambda z\) as close to \(y\) as we like. Take \(x=z/c\). Then \(\|x\|\le\delta^{-1}\|y\|\) and

$$
\|y-\Lambda x\|\le\|y-\Lambda z\|+\Big(1-\frac1c\Big)\|\Lambda z\| ,
$$

which is less than \(\varepsilon\) if \(c\) is close to \(1\) and \(\Lambda z\) is close to \(y\).
:::

:::fix 교정
노트는 \(\|x\|<\frac{2k}{\eta}c\|y\|\)인 \(x\)를 얻은 뒤 "\(c\to1\)"로 두었다. \(x\)가 \(c\)에 따라 달라지므로 그대로는 극한을 취할 수 없다. 위처럼 \(x\)를 \(1/c\)배 해서 고친다.
:::

:::proof Step 3. successive approximation
Let \(y\in\delta V\) and \(\varepsilon>0\). By Step 2 there is \(x_1\) with \(\|x_1\|<1\) and \(\|y-\Lambda x_1\|<\frac12\delta\varepsilon\). Suppose \(x_1,\dots,x_n\) are chosen with

$$
\|y-\Lambda x_1-\dots-\Lambda x_n\|<2^{-n}\delta\varepsilon .
$$

Step 2, applied to the left side vector, gives \(x_{n+1}\) with \(\|x_{n+1}\|<2^{-n}\varepsilon\) such that the same holds with \(n+1\). Put \(s_n=x_1+\dots+x_n\). Then \(\{s_n\}\) is a Cauchy sequence, and since \(X\) is complete, \(s_n\to x\). Moreover

$$
\|x\|\le\|x_1\|+\sum_{n=2}^{\infty}\|x_n\|<1+\varepsilon .
$$

\(\Lambda\) is continuous, so \(\Lambda s_n\to\Lambda x\), and \(\Lambda s_n\to y\). Hence \(\Lambda x=y\).
:::

:::proof Step 4. conclusion
We have shown \(\Lambda((1+\varepsilon)U)\supset\delta V\), that is,

$$
\Lambda(U)\supset\frac{\delta}{1+\varepsilon}V\qquad(\varepsilon>0).
$$

The union of the right sides over \(\varepsilon>0\) is \(\delta V\): if \(\|y\|<\delta\), then \(\|y\|<\delta/(1+\varepsilon)\) for some \(\varepsilon>0\). Hence \(\Lambda(U)\supset\delta V\). ∎
:::
