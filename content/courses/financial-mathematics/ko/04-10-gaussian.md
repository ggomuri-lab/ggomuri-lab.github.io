:::def 4.3.1 Gaussian process
모든 시간 \(0<t_1<\dots<t_n\)에서 random vector \((X(t_1),\dots,X(t_n))\)이 multivariate normal distribution을 갖는 stochastic process \(X(t)\), \(t\ge0\)를 **Gaussian process**라 한다.
:::

:::note
Gaussian process의 분포는 평균 \(m(t)=\mathbb E[X(t)]\)와 covariance \(c(s,t)=\operatorname{Cov}(X(s),X(t))\), \(s,t\ge0\)로 결정된다.
:::

:::ex Brownian motion is Gaussian
\(W\)가 \(m(t)=0\), \(c(s,t)=s\wedge t\)인 Gaussian process임을 보여라.
:::

:::proof
\(0<t_1<\dots<t_n\)에서 증분 \(W(t_1),W(t_2)-W(t_1),\dots,W(t_n)-W(t_{n-1})\)은 independent normal이고, \((W(t_1),\dots,W(t_n))\)은 그 linear image이다. \(\mathbb E[W(t)]=0\)이고 \(0\le s\le t\)이면

$$
\operatorname{Cov}(W(s),W(t))=\mathbb E[W(s)W(t)]=\mathbb E[W(s)(W(t)-W(s))]+\mathbb E[W^2(s)]=s .
$$

마찬가지로 \(t\le s\)이면 \(t\)이다. 따라서 \(c(s,t)=s\wedge t\)이다. ∎
:::
