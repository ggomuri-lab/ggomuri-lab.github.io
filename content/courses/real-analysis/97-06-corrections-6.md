---
chapter: Review Notes
title: Corrections in Chapter 6
---
:::fix 6.1 Compact Operators and the Adjoint
노트에는 \(\dim V=\dim W\)가 없다. 이 조건이 없으면 surjective와 injective는 동치가 아니다. 또 injective의 조건은 \(\ker A=\emptyset\)이 아니라 \(\ker A=\{0\}\)이다.
:::

:::fix 6.1 Compact Operators and the Adjoint
노트는 6.2의 "converse is also true"라고 적었다. 일반 Banach space에서는 거짓이다(Enflo의 반례: approximation property가 없는 공간). \(F\)가 Hilbert space이면 참이다.
:::

:::fix 6.2 Riesz's Lemma and Riesz's Theorem
노트는 "metric space에서 compact ⇔ 모든 bounded sequence가 convergent subsequence를 갖는다"고 적었다. 바른 말은 "compact ⇔ **그 집합 안의** 모든 sequence가 그 집합의 점으로 수렴하는 subsequence를 갖는다"이다. bounded 수열 조건은 \(\mathbb R^n\)에서의 이야기이며, 바로 이 정리가 무한 차원에서는 틀림을 보여 준다.
:::

:::fix 6.2 The Fredholm Alternative
노트에서 \(E_2\)가 closed subspace라는 부분은 비어 있어 (b)로 채웠다. \(E_2\ne E_1\)의 논증(\(Tx_1\in E_1\), \(Tx_2\in E\setminus E_1\))은 성립하지 않아 위의 injectivity 논증으로 바꿨다.
:::

:::fix 6.3 The Spectrum of a Compact Operator
노트는 eigenvalue를 \(N(I-\lambda T)\ne\{0\}\)로 적었는데 \(N(T-\lambda I)\)이다.
:::

:::fix 6.3 The Spectrum of a Compact Operator
노트가 든 이유 "\(\|Tx\|\le\|T\|\) for \(\|x\|=1\)"은 eigenvalue가 \([-\|T\|,\|T\|]\)에 있다는 것만 보인다. spectrum 전체에는 위의 Neumann series가 필요하다.
:::

:::fix 6.3 The Spectrum of a Compact Operator
노트는 중간에 "\(T^{-1}\)가 compact"임을 보이려 했는데, 그 open cover 논증은 성립하지 않고 필요하지도 않다. \(T\)가 compact이고 \(T^{-1}\)가 bounded인 것으로 충분하다.
:::

:::fix 6.3 The Spectrum of a Compact Operator
노트는 "\(\lim\|Tu_n/\lambda_n-Tu_m/\lambda_m\|\)이 diverges"라고 적었다. 발산하는 것이 아니라 \(\frac12\) 이상으로 떨어져 있어 convergent subsequence가 없는 것이고, 그것이 compactness에 모순이다.
:::

:::fix 6.2 Variations and Absolute Continuity
노트는 \(\mu^+,\mu^-\)를 "positive measure, negative measure"라고 불렀는데, 둘 다 positive measure이고 이름은 positive variation, negative variation이다. 상계의 \(<\)는 \(\le\)이다.
:::

:::fix 6.2 Variations and Absolute Continuity
노트는 mutually singular를 "즉 \(\lambda_1(B)=0=\lambda_2(A)\)"로 바꿔 썼다. complex measure에서는 \(\lambda_1(B)=0\)이어도 \(B\)의 부분집합에서 \(0\)이 아닐 수 있다. 정의는 concentrated 조건, 즉 \(B\)의 **모든** 가측 부분집합에서 \(\lambda_1=0\)이다.
:::

:::fix 6.2 Variations and Absolute Continuity
노트의 (b)는 \(\lambda_1(A_i)=0\), \(\lambda_2(B_j)=0\)으로 첨자가 뒤바뀌어 있고, (c)와 (g)는 "\(\lambda(B)=0\)"만으로 결론지었다. 위처럼 concentration으로 바꿔 증명했다.
:::

:::fix 6.2 Variations and Absolute Continuity
노트는 \(E\in\mathfrak M\)을 분해한다고 시작했는데 분해할 것은 \(X\)이다. \(E_n\)을 disjoint로 잡아야 \(w<1\)이 바로 나오고, \(w\in L^1(\mu)\)도 확인해야 한다.
:::

:::fix Lebesgue–Stieltjes Measures (Folland)
노트는 "increasing right continuous \(F\)와 \(\mathbb R\)의 Borel measure가 1-1 대응"이라고 적었다. measure는 bounded set에서 유한해야 하고, \(F\)는 상수 차이를 무시해야 1-1이 된다.
:::

:::fix Lebesgue–Stieltjes Measures (Folland)
노트는 점질량 부분을 \(\int_E\sum\delta(x-x_i)\,dm\)으로 적었다. Lebesgue measure에 대한 적분은 점질량을 만들 수 없으므로 불연속점에서의 jump의 합으로 써야 한다.
:::

:::fix 6.3 The Lebesgue–Radon–Nikodym Theorem
노트는 Step 4에서 "\(B\)의 점에서 \(1-g^{n+1}=1\)"이라고 적고 좌변의 극한을 \(\lambda(E)=\lambda(E\cap A)\)로 썼다. \(B\)에서는 \(g=1\)이므로 \(1-g^{n+1}=0\)이고, 극한은 \(\lambda(E\cap A)\)이다. 그 밖에 "\(\lambda_a\in L^1(\mu)\)"는 \(h\in L^1(\mu)\)이고, "\(\mu(E)<0\)"은 \(\mu(E)=0\)이다. 유일성 증명은 노트에 없어 덧붙였다.
:::

:::fix 6.4 Consequences of the Radon–Nikodym Theorem
노트는 \(\int_Bh\,d|\mu|=0\)에서 "\(B\)에서 \(h=1\)"이 따라 나온다고 적었다. 따라 나오는 것이 아니라, \(B\)가 null set이므로 \(h=1\)로 **다시 정의**하는 것이다.
:::

:::fix 6.4 The Hahn Decomposition and Functionals on L^p
노트는 \(E\subset B\)이면 \(\mu(E)<0\)이라고 적었다. \(\mu(E)=0\)일 수 있으므로 \(\le0\)이다.
:::

:::fix 6.4 The Riesz Representation Theorem
노트는 \(\mu(X)=\infty\)인 경우를 "If \(\mu(X)=\infty\),"에서 멈췄다. 위의 보충 풀이로 채웠다. 또 \(1<p<\infty\)의 결론 "\(\|g\|_p=\|\Phi\|\)"는 \(\|g\|_q\)이다.
:::
