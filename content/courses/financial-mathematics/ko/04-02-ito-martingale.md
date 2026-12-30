:::thm 4.1.3
\(\alpha(t_i)\)가 square integrable인 adapted simple process \(\alpha\)에 대해

$$
I(t)=\sum_{i=0}^{k-1}\alpha(t_i)\big(W(t_{i+1})-W(t_i)\big)+\alpha(t_k)\big(W(t)-W(t_k)\big)\qquad(t_k\le t<t_{k+1})
$$

는 martingale이다.
:::

:::proof
\(s\le t\), \(s\in[t_l,t_{l+1})\), \(t\in[t_k,t_{k+1})\), \(t_l<t_k\)라 하자. \(I(t)\)를 네 부분으로 나눈다.

$$
I(t)=\underbrace{\sum_{i=0}^{l-1}\alpha(t_i)\Delta_iW}_{①}+\underbrace{\alpha(t_l)\big(W(t_{l+1})-W(t_l)\big)}_{②}+\underbrace{\sum_{i=l+1}^{k-1}\alpha(t_i)\Delta_iW}_{③}+\underbrace{\alpha(t_k)\big(W(t)-W(t_k)\big)}_{④},
$$

여기서 \(\Delta_iW=W(t_{i+1})-W(t_i)\)이다.

① \(t_l\le s\)이므로 \(\mathcal F(s)\)-measurable이다.

② \(\alpha(t_l)\)은 \(\mathcal F(s)\)-measurable이고 \(W\)는 martingale이며 \(t_{l+1}>s\)이므로

$$
\mathbb E\big[\alpha(t_l)(W(t_{l+1})-W(t_l))\mid\mathcal F(s)\big]=\alpha(t_l)\big(W(s)-W(t_l)\big).
$$

따라서 \(\mathbb E[①+②\mid\mathcal F(s)]=I(s)\)이다.

③ \(i\ge l+1\)이면 \(t_i>s\)이므로 tower property에 의해

$$
\mathbb E\big[\alpha(t_i)\Delta_iW\mid\mathcal F(s)\big]=\mathbb E\Big[\alpha(t_i)\big(\mathbb E[W(t_{i+1})\mid\mathcal F(t_i)]-W(t_i)\big)\,\Big|\,\mathcal F(s)\Big]=0 .
$$

④도 같은 방법으로 \(0\)이다. 따라서 \(\mathbb E[I(t)\mid\mathcal F(s)]=I(s)\)이다. \(s\)와 \(t\)가 같은 구간에 있으면 \(I(t)-I(s)=\alpha(t_k)(W(t)-W(s))\)이고 그 conditional expectation은 \(0\)이다. ∎
:::

:::fix 교정
노트의 증명은 \(s\)와 \(t\)가 서로 다른 구간에 있는 경우(\(t_l<t_k\))만 다룬다. 같은 구간인 경우를 마지막 줄에 덧붙였다.
:::

:::thm 4.1.4 Properties for simple processes
\(\alpha\)가 \(W\)의 filtration \(\mathcal F(t)\)에 adapted인 simple process이고 \(\mathbb E\big[\int_0^t\alpha^2(s)\,ds\big]<\infty\)라 하자.

1. (Zero mean) \(\int_0^t\alpha\,dW\), \(0\le t\le T\)는 martingale이고 \(\mathbb E\big[\int_0^t\alpha\,dW\big]=0\).
2. (Itô isometry) \(\operatorname{Var}\Big(\int_0^T\alpha\,dW\Big)=\mathbb E\Big[\int_0^T\alpha^2(s)\,ds\Big]\).
3. \(X(t)=\int_0^t\alpha\,dW\)이면 \([X,X](t)=\int_0^t\alpha^2(s)\,ds\).
4. 각 \(\omega\)에 대해 \(t\mapsto\int_0^t\alpha\,dW\)는 continuous.
:::

:::proof 1.
\(\alpha(t_i)\)는 \(\mathcal F(t_i)\)-measurable이고 \(t_i\) 이후의 증분은 \(\mathcal F(t_i)\)와 independent이므로

$$
\mathbb E\big[\alpha(t_i)\Delta_iW\big]=\mathbb E[\alpha(t_i)]\;\mathbb E[\Delta_iW]=0 .
$$

\(i\)에 대해 더하면(마지막 항은 \(W(t)\)를 사용) \(\mathbb E[I(t)]=0\)이다. ∎
:::

:::fix 교정
노트는 \(\mathbb E\big[\sum\alpha(t_i)\Delta_iW\big]=\sum\alpha(t_i)\,\mathbb E[\Delta_iW]\)로 적었다. \(\alpha(t_i)\)는 random variable이라 기댓값 밖으로 꺼낼 수 없다. independence로 곱의 기댓값을 나누어야 한다.
:::

:::proof 2.
\(j<k\)에서 \(D_j=W(t_{j+1})-W(t_j)\), \(D_k=W(t)-W(t_k)\)라 하자. 그러면 \(I(t)=\sum_{j=0}^{k}\alpha(t_j)D_j\)이고

$$
I^2(t)=\sum_{j=0}^{k}\alpha^2(t_j)D_j^2+2\sum_{0\le i<j\le k}\alpha(t_i)\alpha(t_j)D_iD_j .
$$

\(i<j\)이면 \(\alpha(t_i)\alpha(t_j)D_i\)는 \(\mathcal F(t_j)\)-measurable이고 \(D_j\)는 \(\mathcal F(t_j)\)와 independent이므로

$$
\mathbb E[\alpha(t_i)\alpha(t_j)D_iD_j]=\mathbb E[\alpha(t_i)\alpha(t_j)D_i]\;\mathbb E[D_j]=0 .
$$

또 \(D_j^2\)은 \(\mathcal F(t_j)\)와 independent이다. 따라서

$$
\mathbb E[I^2(t)]=\sum_{j=0}^{k}\mathbb E[\alpha^2(t_j)]\,\mathbb E[D_j^2]=\sum_{j=0}^{k-1}\mathbb E[\alpha^2(t_j)](t_{j+1}-t_j)+\mathbb E[\alpha^2(t_k)](t-t_k).
$$

\(\alpha^2\)은 각 구간에서 constant이므로 우변은 \(\mathbb E\big[\int_0^t\alpha^2(s)\,ds\big]\)이다. ∎
:::

3은 Shreve, Stochastic Calculus for Finance를 참조한다.
