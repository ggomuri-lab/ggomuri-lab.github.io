\(X\)를 portfolio \(\Delta\)의 가치, \(\zeta\)를 Exercise 5.2.2의 state price density라 하자.

:::thm The discounted wealth
\(\zeta(t)X(t)\)는 (적분가능 조건 아래) martingale이므로 \(\mathbb E[\zeta(t)X(t)]=X(0)\)이다.
:::

:::proof
Itô product rule에 의해

$$
d(\zeta X)=\zeta\,dX+X\,d\zeta+dX\,d\zeta=\big(\Delta\,\sigma\,S\,\zeta-\theta X\zeta\big)\,dW .
$$

Itô integral은 integrand가 square integrable이면 martingale이므로 \(\mathbb E[\zeta(t)X(t)]=\mathbb E[\zeta(0)X(0)]=X(0)\)이다. ∎
:::

:::fix 교정
\(dW\) 항만 남는 것에서 바로 martingale은 아니고 local martingale이다. martingale이 되려면 integrand의 적분가능 조건이 필요하다.
:::

portfolio \(\Delta\)가 \(X(T)=V(T)\)를 달성하면 \(\mathbb E[\zeta(T)V(T)]=X(0)\)이다. 따라서 \(X(0)\)은 payoff \(V(T)\)를 갖는 파생상품을 hedging하기 위해 필요한 초기 자본이다.
