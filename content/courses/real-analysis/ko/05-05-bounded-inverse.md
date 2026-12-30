:::thm 5.10
\(X,Y\)를 Banach space, \(\Lambda\)를 \(X\)에서 \(Y\) **위로의** bounded linear map이고 one-to-one이라 하자. 그러면 다음을 만족하는 \(\delta>0\)가 있다.

$$
\|\Lambda x\|\ge\delta\|x\|\qquad(x\in X).
$$

다시 말해 \(\Lambda^{-1}\)는 \(Y\)에서 \(X\) 위로의 bounded linear map이다.
:::

:::fix 교정
노트의 가정에는 "one-to-one"만 있다. onto가 없으면 open mapping theorem을 쓸 수 없고 결론도 거짓일 수 있다. 예: \(\ell^2\)에서 \((x_n)\mapsto(x_n/n)\).
:::

:::proof The inequality
5.9의 \(\delta\)를 택한다. \(\Lambda\)가 bijective이므로 \(\Lambda(U)\supset\delta V\)는 \(\|\Lambda x\|<\delta\)이면 \(\|x\|<1\)임을 뜻한다. 즉 \(\|x\|\ge1\)이면 \(\|\Lambda x\|\ge\delta\)이다. \(x\ne0\)이면 \(x/\|x\|\)에 적용하여

$$
\Big\|\Lambda\frac{x}{\|x\|}\Big\|\ge\delta,
$$

즉 \(\|\Lambda x\|\ge\delta\|x\|\)이다.
:::

:::proof The inverse
\(\Lambda^{-1}: Y\to X\)는 linear이다: \(y_1=\Lambda x_1\), \(y_2=\Lambda x_2\)이면

$$
\Lambda^{-1}(\alpha y_1+\beta y_2)=\Lambda^{-1}\big(\Lambda(\alpha x_1+\beta x_2)\big)=\alpha\Lambda^{-1}y_1+\beta\Lambda^{-1}y_2 .
$$

위 부등식에서 \(\|y\|\ge\delta\|\Lambda^{-1}y\|\)이다. 따라서 \(\|\Lambda^{-1}\|\le1/\delta\). ∎
:::
