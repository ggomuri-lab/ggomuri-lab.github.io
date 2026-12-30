variance는 자료가 얼마나 퍼졌는지는 알려주지만 모양(치우침, 뾰족함)은 알려주지 않는다.

:::def Skewness and excess kurtosis
$$
S(X)=\frac1n\sum_{i=1}^{n}\frac{(X_i-\bar X)^3}{\sigma^3},\qquad K(X)=\frac1n\sum_{i=1}^{n}\frac{(X_i-\bar X)^4}{\sigma^4}-3 .
$$

대칭분포이면 \(S=0\)이다. \(S>0\)이면 오른쪽 꼬리가 길고, \(S<0\)이면 왼쪽 꼬리가 길다. \(3\)을 빼는 것은 \(Z\sim N(0,1)\)에서 \(\mathbb E[Z^4]=3\)이기 때문이다. \(K>0\)이면 normal distribution보다 뾰족하고 꼬리가 두껍고, \(K<0\)이면 더 완만하다.
:::

:::fix 교정
노트는 왜도가 음수이면 "왼쪽으로 치우친 분포"라고 적었다. 음의 왜도는 **꼬리**가 왼쪽에 길고 자료는 오른쪽에 몰려 있다는 뜻이다.
:::
