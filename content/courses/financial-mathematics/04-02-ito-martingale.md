---
chapter: Chapter 4. Itô Integral
title: 4.1 The Itô Integral Is a Martingale
---
:::thm 4.1.3
For an adapted simple process \(\alpha\) with square integrable \(\alpha(t_i)\),

$$
I(t)=\sum_{i=0}^{k-1}\alpha(t_i)\big(W(t_{i+1})-W(t_i)\big)+\alpha(t_k)\big(W(t)-W(t_k)\big)\qquad(t_k\le t<t_{k+1})
$$

is a martingale.
:::

:::proof
Let \(s\le t\) with \(s\in[t_l,t_{l+1})\), \(t\in[t_k,t_{k+1})\), \(t_l<t_k\). Split \(I(t)\) into four parts:

$$
I(t)=\underbrace{\sum_{i=0}^{l-1}\alpha(t_i)\Delta_iW}_{①}+\underbrace{\alpha(t_l)\big(W(t_{l+1})-W(t_l)\big)}_{②}+\underbrace{\sum_{i=l+1}^{k-1}\alpha(t_i)\Delta_iW}_{③}+\underbrace{\alpha(t_k)\big(W(t)-W(t_k)\big)}_{④},
$$

where \(\Delta_iW=W(t_{i+1})-W(t_i)\).

① is \(\mathcal F(s)\)-measurable, since \(t_l\le s\).

② Since \(\alpha(t_l)\) is \(\mathcal F(s)\)-measurable and \(W\) is a martingale with \(t_{l+1}>s\),

$$
\mathbb E\big[\alpha(t_l)(W(t_{l+1})-W(t_l))\mid\mathcal F(s)\big]=\alpha(t_l)\big(W(s)-W(t_l)\big).
$$

So \(\mathbb E[①+②\mid\mathcal F(s)]=I(s)\).

③ For \(i\ge l+1\), \(t_i>s\), so by the tower property

$$
\mathbb E\big[\alpha(t_i)\Delta_iW\mid\mathcal F(s)\big]=\mathbb E\Big[\alpha(t_i)\big(\mathbb E[W(t_{i+1})\mid\mathcal F(t_i)]-W(t_i)\big)\,\Big|\,\mathcal F(s)\Big]=0 .
$$

④ is \(0\) in the same way. Therefore \(\mathbb E[I(t)\mid\mathcal F(s)]=I(s)\). If \(s\) and \(t\) lie in the same interval, \(I(t)-I(s)=\alpha(t_k)(W(t)-W(s))\), whose conditional expectation is \(0\). ∎
:::

:::fix 교정
노트의 증명은 \(s\)와 \(t\)가 서로 다른 구간에 있는 경우(\(t_l<t_k\))만 다룬다. 같은 구간인 경우를 마지막 줄에 덧붙였다.
:::

:::thm 4.1.4 Properties for simple processes
Let \(\alpha\) be a simple process adapted to a filtration \(\mathcal F(t)\) of \(W\), with \(\mathbb E\big[\int_0^t\alpha^2(s)\,ds\big]<\infty\).

1. (Zero mean) \(\int_0^t\alpha\,dW\), \(0\le t\le T\), is a martingale, and \(\mathbb E\big[\int_0^t\alpha\,dW\big]=0\).
2. (Itô isometry) \(\operatorname{Var}\Big(\int_0^T\alpha\,dW\Big)=\mathbb E\Big[\int_0^T\alpha^2(s)\,ds\Big]\).
3. With \(X(t)=\int_0^t\alpha\,dW\): \([X,X](t)=\int_0^t\alpha^2(s)\,ds\).
4. For each \(\omega\), \(t\mapsto\int_0^t\alpha\,dW\) is continuous.
:::

:::proof 1.
\(\alpha(t_i)\) is \(\mathcal F(t_i)\)-measurable and the increment after \(t_i\) is independent of \(\mathcal F(t_i)\), so

$$
\mathbb E\big[\alpha(t_i)\Delta_iW\big]=\mathbb E[\alpha(t_i)]\;\mathbb E[\Delta_iW]=0 .
$$

Summing over \(i\) (with \(W(t)\) in the last term) gives \(\mathbb E[I(t)]=0\). ∎
:::

:::fix 교정
노트는 \(\mathbb E\big[\sum\alpha(t_i)\Delta_iW\big]=\sum\alpha(t_i)\,\mathbb E[\Delta_iW]\)로 적었다. \(\alpha(t_i)\)는 random variable이라 기댓값 밖으로 꺼낼 수 없다. independence로 곱의 기댓값을 나누어야 한다.
:::

:::proof 2.
Let \(D_j=W(t_{j+1})-W(t_j)\) for \(j<k\) and \(D_k=W(t)-W(t_k)\). Then \(I(t)=\sum_{j=0}^{k}\alpha(t_j)D_j\) and

$$
I^2(t)=\sum_{j=0}^{k}\alpha^2(t_j)D_j^2+2\sum_{0\le i<j\le k}\alpha(t_i)\alpha(t_j)D_iD_j .
$$

For \(i<j\), \(\alpha(t_i)\alpha(t_j)D_i\) is \(\mathcal F(t_j)\)-measurable and \(D_j\) is independent of \(\mathcal F(t_j)\), so

$$
\mathbb E[\alpha(t_i)\alpha(t_j)D_iD_j]=\mathbb E[\alpha(t_i)\alpha(t_j)D_i]\;\mathbb E[D_j]=0 .
$$

Also \(D_j^2\) is independent of \(\mathcal F(t_j)\). Hence

$$
\mathbb E[I^2(t)]=\sum_{j=0}^{k}\mathbb E[\alpha^2(t_j)]\,\mathbb E[D_j^2]=\sum_{j=0}^{k-1}\mathbb E[\alpha^2(t_j)](t_{j+1}-t_j)+\mathbb E[\alpha^2(t_k)](t-t_k).
$$

Since \(\alpha^2\) is constant on each interval, the right side is \(\mathbb E\big[\int_0^t\alpha^2(s)\,ds\big]\). ∎
:::

For 3, see Shreve, Stochastic Calculus for Finance.
