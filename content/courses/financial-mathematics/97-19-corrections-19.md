---
chapter: Review Notes
title: Corrections in Chapter 19
---
:::fix 19.1 Equivalent Probability Measures
노트의 정리에는 \(X(0)=0\)이 빠져 있다.
:::

:::fix 19.2 Finding the Density
이 계산은 \(L_t\)의 **후보를 찾는** 과정이다. 노트는 cylinder set에서 \(\mathbb Q\ll\mathbb P\)가 바로 나온다고 했지만, 한 시점의 분포만으로는 알 수 없다. 또 "\(d\mathbb Q/d\mathbb P\)가 \(\mathcal F_t\)-measurable"이 아니라, \(\mathcal F_t\)의 집합에서는 \(L\)을 \(\mathbb E[L\mid\mathcal F_t]\)로 바꿔 적분할 수 있다는 것이 맞다.
:::

:::fix 19.2 Finding the Density
노트는 이유를 "\(L_t\)가 \(\mathcal F_t\)-measurable이므로 \(\mathcal F_s\)-measurable"이라고 적었는데 일반적으로 성립하지 않는다. 필요한 것은 조건부 기댓값의 정의와 martingale 성질이다.
:::

:::fix 19.4 Girsanov's Theorem
노트의 중간 식 우변은 \(\mathbb E^{\mathbb Q}[X_t^2L_tL_s^{-1}\mid\mathcal F_s]\)로 적혀 있는데, Lemma 19.3에 의해 \(\mathbb P\)에 대한 \(\mathbb E\)이다.
:::
