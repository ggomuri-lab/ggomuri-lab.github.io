:::def Three means
**arithmetic mean**은 자료의 합을 개수로 나눈 값이다.

$$
\bar X=\frac1n\sum_{i=1}^{n}X_i .
$$

**geometric mean**은 곱의 \(n\)제곱근이며, 곱셈으로 결합하는 양에 쓴다.

$$
G=\Big(\prod_{i=1}^{n}X_i\Big)^{1/n}.
$$

**harmonic mean**은 역수의 평균의 역수이며, 평균 변화율에 쓴다.

$$
H=\Big(\frac1n\sum_{i=1}^{n}\frac{1}{X_i}\Big)^{-1}.
$$
:::

:::def Variance and standard deviation
variance는 mean이 보여주지 못하는 자료의 퍼짐을 잰다.

$$
\operatorname{Var}(X)=\frac1n\sum_{i=1}^{n}(X_i-\bar X)^2,\qquad\sigma(X)=\sqrt{\operatorname{Var}(X)} .
$$
:::

:::fix 교정
노트의 식은 \(n\)으로 나누는 모분산이다. 표본분산은 \(n-1\)로 나눈다.
:::
