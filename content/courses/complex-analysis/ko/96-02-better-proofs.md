:::ex Exercise 12.2: Schwarz–Pick 형태
:::

:::proof Shorter proof
disc의 Schwarz–Pick을 upper half plane으로 옮기면

$$
|f'(z)|\le\frac{1-|f(z)|^2}{2\,\operatorname{Im}z}.
$$

\(z=i\)에서 \(|f'(i)|\le\frac12\)이고, 등호는 \(f(i)=0\)이며 \(f\)가 disc 위로의 conformal map일 때 성립한다. ∎
:::

:::ex Exercise 12.15: 세 경우 대신 한 번에
:::

:::proof Shorter proof
그런 수열이 없다고 하자. 그러면 \(|z|\to1\)일 때 \(|f(z)|\to\infty\)이다. 따라서 \(f\)의 zero는 유한 개이다. 이 zero를 multiplicity까지 갖는 polynomial을 \(P\)라 하자. \(h=P/f\)는 \(\mathbb D\)에서 holomorphic이고 \(|z|\to1\)일 때 \(h(z)\to0\)이다. maximum modulus theorem에 의해 \(h\equiv0\), 즉 \(P\equiv0\)이 되어 모순이다. ∎
:::

:::ex Exercise 15.23: Jensen's formula로 두 줄
:::

:::proof Shorter proof
\(g=1-f\), \(g(0)=1\)에 Jensen's formula를 적용한다.

$$
0=\log|g(0)|=\sum_{n=1}^{N}\log|\lambda_n|+\frac{1}{2\pi}\int_{-\pi}^{\pi}\log|1-f(e^{i\theta})|\,d\theta .
$$

\(\mathbb T\)에서 \(|1-f|\ge2\)이므로 \(\sum\log|\lambda_n|\le-\log2\), 즉 \(|\lambda_1\cdots\lambda_N|\le\frac12\)이다. 등호가 되려면 \(\mathbb T\)에서 \(|1-f|=2\), 따라서 \(f=3\)이어야 하는데 불가능하다. ∎
:::
