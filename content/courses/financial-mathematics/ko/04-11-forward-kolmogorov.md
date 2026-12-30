:::ex Exercise 7: the forward price
주가가 geometric Brownian motion \(dS(t)=\mu S\,dt+\sigma S\,dW(t)\)를 따른다고 하자. 무배당 주식의 시간 \(t\)에서의 forward price는 \(F(t)=S(t)e^{r(T-t)}\)이다. 다음을 보여라.

$$
dF(t)=(\mu-r)F(t)\,dt+\sigma F(t)\,dW(t),
$$

즉 forward price도 geometric Brownian motion이다.
:::

:::proof
\(f(t,s)=se^{r(T-t)}\)라 하면 \(f_t=-rse^{r(T-t)}\), \(f_s=e^{r(T-t)}\), \(f_{ss}=0\)이다. Itô–Doeblin formula에 의해

$$
dF=-rSe^{r(T-t)}\,dt+e^{r(T-t)}\,dS=(\mu-r)F\,dt+\sigma F\,dW.\quad∎
$$
:::

:::thm Kolmogorov's extension theorem
\((\mathbb R^n,\mathcal B(\mathbb R^n))\) 위의 probability measure \(\mu_n\)이 **consistent**하다고 하자.

$$
\mu_{n+1}\big((a_1,b_1]\times\cdots\times(a_n,b_n]\times\mathbb R\big)=\mu_n\big((a_1,b_1]\times\cdots\times(a_n,b_n]\big).
$$

그러면 \((\mathbb R^{\mathbb N},\mathcal B(\mathbb R^{\mathbb N}))\) 위에 다음을 만족하는 probability measure \(\mathbb P\)가 유일하게 존재한다.

$$
\mathbb P\big(\omega:\omega_i\in(a_i,b_i],\ 1\le i\le n\big)=\mu_n\big((a_1,b_1]\times\cdots\times(a_n,b_n]\big).
$$
:::

:::fix 교정
노트는 \(\mathbb P\)가 \((\mathbb R^n,\mathcal B(\mathbb R^n))\) 위의 measure라고 적었는데 무한 곱공간 \(\mathbb R^{\mathbb N}\) 위의 measure이다.
:::
