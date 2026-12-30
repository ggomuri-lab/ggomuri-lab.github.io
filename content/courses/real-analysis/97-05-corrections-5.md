---
chapter: Review Notes
title: Corrections in Chapter 5
---
:::fix 5.2 Baire's Theorem and the Uniform Boundedness Principle
노트는 "no empty open subsets"라고 적었는데 nonempty open subset이다. first category의 정의도 "모든 countable union이 \(X\)"가 아니라 "\(X\)가 어떤 countable union으로 쓰인다"이다.
:::

:::fix 5.2 Pointwise Limits of Bounded Operators
노트는 \(\Lambda_nx\to y_x\)와 \(\|\Lambda_nx\|\to\|y_x\|\)를 동치로 적었는데 앞에서 뒤만 나온다. 증명에 필요한 것도 그 방향뿐이다.
:::

:::fix 5.3 The Open Mapping Theorem
노트는 \(\Lambda(B_X(0;r))\supset\delta B_Y(0;r)\)를 쓴 뒤 \(B_Y(y_0;r)\subset\Lambda(G)\)라고 결론지었다. 반지름은 \(\delta r\)이다.
:::

:::fix 5.3 The Open Mapping Theorem
노트는 \(\|x\|<\frac{2k}{\eta}c\|y\|\)인 \(x\)를 얻은 뒤 "\(c\to1\)"로 두었다. \(x\)가 \(c\)에 따라 달라지므로 그대로는 극한을 취할 수 없다. 위처럼 \(x\)를 \(1/c\)배 해서 고친다.
:::

:::fix 5.3 The Bounded Inverse Theorem
노트의 가정에는 "one-to-one"만 있다. onto가 없으면 open mapping theorem을 쓸 수 없고 결론도 거짓일 수 있다. 예: \(\ell^2\)에서 \((x_n)\mapsto(x_n/n)\).
:::

:::fix 5.4 The Hahn–Banach Theorem
노트는 "projection theorem이 normed space로 확장되는가? Yes"라고 적었다. 일반 normed space에서는 가장 가까운 점이 없거나 여러 개일 수 있다. Hahn–Banach가 옮겨 주는 것은 projection 자체가 아니라 orthogonality를 대신할 functional이다(5.8의 minimum norm 문제 참조).
:::

:::fix 5.4 The Hahn–Banach Theorem
노트는 한 차원을 늘리는 단계에서 "항상 확장 가능"으로 끝냈다. 차원이 무한하면 Zorn's lemma(Rudin은 Hausdorff maximality theorem)가 필요하고, 복소 공간은 real part를 써서 따로 다뤄야 한다. 또 \(B_y\)는 \(f(y)+\|y-x_0\|\)이다(노트에는 부호가 \(-\)).
:::

:::fix 5.4 Consequences of the Hahn–Banach Theorem
노트는 \(M'\) 위에서 \(f\)를 만든 뒤 바로 끝냈다. \(X\) 전체의 functional이 되려면 Hahn–Banach로 확장해야 한다.
:::

:::fix Basic Concepts of the Dual Space
노트는 "\(\exists M<\infty\)"라고 적었는데 지수 \(N\)이다. 또 마지막 부등식은 "\(x_n^*\)의 연속성"이 아니라 \(x\)를 고정하고 \(n\to\infty\)로 보내서 얻는다.
:::

:::fix 5.7 Alignment and Orthogonal Complements
노트는 \(X=(X^*)^*\)라고만 적었다. 단순히 어떤 isometric isomorphism이 있는 것으로는 부족하고(James space가 반례), natural map \(J\)가 onto여야 한다.
:::

:::fix 5.8 Minimum Norm Problems
노트에는 \(x\notin\bar M\)이 없다. \(M\)이 dense이면 \(M^\perp=\{0\}\)이라 nonzero \(x^*\)가 없으므로, \(x\in M\)에서 \(m_0=x\)인 경우 (⇒)가 거짓이 된다.
:::
