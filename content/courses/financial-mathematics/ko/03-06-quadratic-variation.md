quadratic variation은 확률과정의 변동성을 나타내는 단위 중 하나로, 확률과정과 Brownian motion에 널리 사용된다.

:::def 3.3.1 Quadratic variation of a function
\(f\)를 \([0,T]\) 위의 함수, \(\Pi:0=t_0<t_1<\dots<t_n=T\)를 partition, \(\|\Pi\|=\max_{1\le i\le n}|t_i-t_{i-1}|\)라 하자. 극한이 존재할 때, 시간 \(T\)까지의 \(f\)의 **quadratic variation**은

$$
[f,f]_T=\lim_{\|\Pi\|\to0}\sum_{i=1}^{n}\big[f(t_i)-f(t_{i-1})\big]^2 .
$$
:::

:::thm 3.3.2
\(f\)가 \([0,T]\)에서 continuously differentiable이면 \([f,f]_T=0\)이다.
:::

:::proof
mean value theorem에 의해 다음을 만족하는 \(t_i^*\in[t_{i-1},t_i]\)가 있다.

$$
\sum_{i=1}^{n}\big[f(t_i)-f(t_{i-1})\big]^2=\sum_{i=1}^{n}|f'(t_i^*)|^2(t_i-t_{i-1})^2\le\|\Pi\|\sum_{i=1}^{n}|f'(t_i^*)|^2(t_i-t_{i-1}).
$$

마지막 합은 \(\int_0^T|f'(t)|^2dt<\infty\)로 가고 \(\|\Pi\|\to0\)이다. ∎
:::

:::def Modes of convergence
모든 \(\varepsilon>0\)에서 \(\mathbb P(|X_n-X|>\varepsilon)\to0\)이면 \(X_n\to X\) **in probability**, \(\mathbb E|X_n-X|^p\to0\)이면 **in \(L^p\)** \((p\ge1)\), \(\mathbb P(\lim X_n=X)=1\)이면 **almost surely**이다.
:::

:::thm Proposition
\(X_n\to X\) in \(L^p\)이면 \(X_n\to X\) in probability이다.
:::

:::proof
Markov's inequality에 의해

$$
\mathbb P(|X_n-X|>\varepsilon)=\mathbb P(|X_n-X|^p>\varepsilon^p)\le\frac{1}{\varepsilon^p}\,\mathbb E|X_n-X|^p\to0.\quad∎
$$
:::

:::def Quadratic variation of a process
$$
[X,X]_T=\lim_{\|\Pi\|\to0}\sum_{i=1}^{n}\big(X(t_i)-X(t_{i-1})\big)^2\quad\text{in probability.}
$$
:::

:::thm Scaling invariance
\(W\)가 Brownian motion이고 \(a>0\)이면 \(X(t)=\frac{1}{\sqrt a}W(at)\)도 Brownian motion이다.
:::

:::proof
\(X(0)=0\)이고 path는 continuous이며, \(W\)의 증분이 independent이므로 겹치지 않는 구간에서의 \(X\)의 증분도 independent이다. \(s<t\)에서 \(X(t)-X(s)\)는 평균 \(0\)인 normal이고

$$
\operatorname{Var}\big(X(t)-X(s)\big)=\frac1a\operatorname{Var}\big(W(at)-W(as)\big)=\frac1a(at-as)=t-s.\quad∎
$$
:::

:::fix 교정
노트는 증분의 분산만 계산했다. Brownian motion임을 보이려면 \(X(0)=0\), 경로의 연속성, 증분의 independence, 정규분포도 확인해야 한다.
:::

:::note Variance of a squared increment
\(0\le s<t\)에서 \(W(t)-W(s)\)는 \(\sqrt{t-s}\,W(1)\)과 같은 분포이므로

$$
\operatorname{Var}\big[(W(t)-W(s))^2\big]=(t-s)^2\,\mathbb E\big[(W(1)^2-1)^2\big]=2(t-s)^2 .
$$
:::

:::fix 교정
노트에는 \(\mathbb E[(W(1)-1)^2]\)로 적혀 있다. \(\mathbb E[(W(1)^2-1)^2]=3-2+1=2\)이다.
:::

:::thm 3.3.3
Brownian motion \(W\)와 모든 \(T\ge0\)에 대해 \(L^2\)에서 \([W,W]_T=T\)이다.
:::

:::proof
\(Q_\Pi=\sum_{i=1}^{n}(W(t_i)-W(t_{i-1}))^2\)라 하자. 그러면

$$
\mathbb E[Q_\Pi]=\sum_{i=1}^{n}(t_i-t_{i-1})=T .
$$

증분이 independent이므로

$$
\operatorname{Var}(Q_\Pi)=\sum_{i=1}^{n}\operatorname{Var}\big((W(t_i)-W(t_{i-1}))^2\big)=2\sum_{i=1}^{n}(t_i-t_{i-1})^2\le2\|\Pi\|\,T\to0 .
$$

따라서 \(L^2\)에서 \(Q_\Pi\to T\)이다. ∎
:::

:::thm Corollary
\(i^2\|\Pi_i\|\to0\)이면 almost surely \(Q_{\Pi_i}\to T\)이다.
:::

:::proof
\(\varepsilon_i=i^2\|\Pi_i\|\)로 두자. Markov's inequality에 의해

$$
\mathbb P\big((Q_{\Pi_i}-T)^2>2\varepsilon_i\big)\le\frac{\mathbb E[(Q_{\Pi_i}-T)^2]}{2\varepsilon_i}\le\frac{2\|\Pi_i\|\,T}{2\varepsilon_i}=\frac{T}{i^2}.
$$

우변은 summable이다. Borel–Cantelli lemma에 의해 \(\mathbb P\big((Q_{\Pi_i}-T)^2>2\varepsilon_i\ \text{i.o.}\big)=0\)이다. \(\varepsilon_i\to0\)이므로 a.s. \(Q_{\Pi_i}\to T\)이다. ∎
:::

:::note The multiplication table
\(\Pi:a=t_0<t_1<\dots<t_n=b\)라 하자.

(1) \(\sum(W(t_i)-W(t_{i-1}))^2\to b-a\) in probability. 비공식적으로 \(dW(t)\,dW(t)=dt\)라 쓴다.

(2) \(W\)가 continuous이므로 \(\big|\sum(W(t_i)-W(t_{i-1}))(t_i-t_{i-1})\big|\le(b-a)\max_i|W(t_i)-W(t_{i-1})|\to0\)이다. \(dW(t)\,dt=0\)이라 쓴다.

(3) \(\sum(t_i-t_{i-1})^2\le(b-a)\max_i(t_i-t_{i-1})\to0\)이다. \(dt\,dt=0\)이라 쓴다.
:::

:::thm 3.3.4 Non-differentiability
고정한 각 \(t\ge0\)에 대해, almost surely \(W\)는 \(t\)에서 미분가능하지 않다.
:::

:::proof
\(q_h=\dfrac{W(t+h)-W(t)}{h}\), \(h>0\)라 하면 \(N(0,1/h)\)이다. 모든 \(M>0\)에 대해

$$
\mathbb P(|q_h|\le M)=\mathbb P\big(|W(1)|\le M\sqrt h\big)\to0\qquad(h\to0).
$$

\(W\)가 \(t\)에서 미분가능하면, 어떤 정수 \(M\)과 모든 작은 \(h\)에서 \(|q_h|\le M\)이다. 고정한 \(M\)과 \(\delta>0\)에 대해 event \(\{\text{모든 }0<h<\delta\text{에서 }|q_h|\le M\}\)의 확률은 많아야 \(\inf_{h<\delta}\mathbb P(|q_h|\le M)=0\)이다. \(M\)과 \(\delta=1/k\)에 대한 countable union의 확률도 \(0\)이다. ∎
:::

:::fix 교정
노트는 \(\mathbb E[q_h^2]\to\infty\)이므로 미분가능하면 모순이라고 했다. 경로마다의 미분가능성은 \(L^2\) 수렴을 주지 않으므로 이 논법은 성립하지 않는다. 위의 증명은 **고정한** \(t\)에 대한 것이다. "모든 \(t\)에서 동시에 미분불가능(nowhere differentiable)"은 더 강한 정리(Paley–Wiener–Zygmund)이며 여기서는 증명하지 않는다.
:::
