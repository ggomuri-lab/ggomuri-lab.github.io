---
chapter: Chapter 3. Brownian Motion
title: 3.3 Quadratic Variation
---
Quadratic variation is one way to measure the volatility of a stochastic process. It is widely used for stochastic processes and Brownian motion.

:::def 3.3.1 Quadratic variation of a function
Let \(f\) be a function on \([0,T]\), \(\Pi:0=t_0<t_1<\dots<t_n=T\) a partition and \(\|\Pi\|=\max_{1\le i\le n}|t_i-t_{i-1}|\). The **quadratic variation** of \(f\) up to time \(T\) is, if the limit exists,

$$
[f,f]_T=\lim_{\|\Pi\|\to0}\sum_{i=1}^{n}\big[f(t_i)-f(t_{i-1})\big]^2 .
$$
:::

:::thm 3.3.2
If \(f\) is continuously differentiable on \([0,T]\), then \([f,f]_T=0\).
:::

:::proof
By the mean value theorem there are \(t_i^*\in[t_{i-1},t_i]\) with

$$
\sum_{i=1}^{n}\big[f(t_i)-f(t_{i-1})\big]^2=\sum_{i=1}^{n}|f'(t_i^*)|^2(t_i-t_{i-1})^2\le\|\Pi\|\sum_{i=1}^{n}|f'(t_i^*)|^2(t_i-t_{i-1}).
$$

The last sum tends to \(\int_0^T|f'(t)|^2dt<\infty\) and \(\|\Pi\|\to0\). ∎
:::

:::def Modes of convergence
\(X_n\to X\) **in probability** if \(\mathbb P(|X_n-X|>\varepsilon)\to0\) for every \(\varepsilon>0\); **in \(L^p\)** \((p\ge1)\) if \(\mathbb E|X_n-X|^p\to0\); **almost surely** if \(\mathbb P(\lim X_n=X)=1\).
:::

:::thm Proposition
If \(X_n\to X\) in \(L^p\), then \(X_n\to X\) in probability.
:::

:::proof
By Markov's inequality,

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
If \(W\) is a Brownian motion and \(a>0\), then \(X(t)=\frac{1}{\sqrt a}W(at)\) is a Brownian motion.
:::

:::proof
\(X(0)=0\), the paths are continuous, and increments of \(X\) over disjoint intervals are independent because those of \(W\) are. For \(s<t\), \(X(t)-X(s)\) is centered normal with

$$
\operatorname{Var}\big(X(t)-X(s)\big)=\frac1a\operatorname{Var}\big(W(at)-W(as)\big)=\frac1a(at-as)=t-s.\quad∎
$$
:::

:::fix 교정
노트는 증분의 분산만 계산했다. Brownian motion임을 보이려면 \(X(0)=0\), 경로의 연속성, 증분의 independence, 정규분포도 확인해야 한다.
:::

:::note Variance of a squared increment
For \(0\le s<t\), since \(W(t)-W(s)\) has the distribution of \(\sqrt{t-s}\,W(1)\),

$$
\operatorname{Var}\big[(W(t)-W(s))^2\big]=(t-s)^2\,\mathbb E\big[(W(1)^2-1)^2\big]=2(t-s)^2 .
$$
:::

:::fix 교정
노트에는 \(\mathbb E[(W(1)-1)^2]\)로 적혀 있다. \(\mathbb E[(W(1)^2-1)^2]=3-2+1=2\)이다.
:::

:::thm 3.3.3
For a Brownian motion \(W\) and every \(T\ge0\), \([W,W]_T=T\) in \(L^2\).
:::

:::proof
Let \(Q_\Pi=\sum_{i=1}^{n}(W(t_i)-W(t_{i-1}))^2\). Then

$$
\mathbb E[Q_\Pi]=\sum_{i=1}^{n}(t_i-t_{i-1})=T .
$$

The increments are independent, so

$$
\operatorname{Var}(Q_\Pi)=\sum_{i=1}^{n}\operatorname{Var}\big((W(t_i)-W(t_{i-1}))^2\big)=2\sum_{i=1}^{n}(t_i-t_{i-1})^2\le2\|\Pi\|\,T\to0 .
$$

Hence \(Q_\Pi\to T\) in \(L^2\). ∎
:::

:::thm Corollary
If \(i^2\|\Pi_i\|\to0\), then \(Q_{\Pi_i}\to T\) almost surely.
:::

:::proof
Put \(\varepsilon_i=i^2\|\Pi_i\|\). By Markov's inequality,

$$
\mathbb P\big((Q_{\Pi_i}-T)^2>2\varepsilon_i\big)\le\frac{\mathbb E[(Q_{\Pi_i}-T)^2]}{2\varepsilon_i}\le\frac{2\|\Pi_i\|\,T}{2\varepsilon_i}=\frac{T}{i^2}.
$$

The right side is summable. By the Borel–Cantelli lemma, \(\mathbb P\big((Q_{\Pi_i}-T)^2>2\varepsilon_i\ \text{i.o.}\big)=0\). Since \(\varepsilon_i\to0\), \(Q_{\Pi_i}\to T\) a.s. ∎
:::

:::note The multiplication table
Let \(\Pi:a=t_0<t_1<\dots<t_n=b\).

(1) \(\sum(W(t_i)-W(t_{i-1}))^2\to b-a\) in probability. We write informally \(dW(t)\,dW(t)=dt\).

(2) \(\big|\sum(W(t_i)-W(t_{i-1}))(t_i-t_{i-1})\big|\le(b-a)\max_i|W(t_i)-W(t_{i-1})|\to0\), since \(W\) is continuous. We write \(dW(t)\,dt=0\).

(3) \(\sum(t_i-t_{i-1})^2\le(b-a)\max_i(t_i-t_{i-1})\to0\). We write \(dt\,dt=0\).
:::

:::thm 3.3.4 Non-differentiability
For each fixed \(t\ge0\), almost surely \(W\) is not differentiable at \(t\).
:::

:::proof
Let \(q_h=\dfrac{W(t+h)-W(t)}{h}\), \(h>0\), which is \(N(0,1/h)\). For every \(M>0\),

$$
\mathbb P(|q_h|\le M)=\mathbb P\big(|W(1)|\le M\sqrt h\big)\to0\qquad(h\to0).
$$

If \(W\) is differentiable at \(t\), then \(|q_h|\le M\) for some integer \(M\) and all small \(h\). For fixed \(M\) and \(\delta>0\), the event \(\{|q_h|\le M \text{ for all }0<h<\delta\}\) has probability at most \(\inf_{h<\delta}\mathbb P(|q_h|\le M)=0\). A countable union over \(M\) and \(\delta=1/k\) still has probability \(0\). ∎
:::

:::fix 교정
노트는 \(\mathbb E[q_h^2]\to\infty\)이므로 미분가능하면 모순이라고 했다. 경로마다의 미분가능성은 \(L^2\) 수렴을 주지 않으므로 이 논법은 성립하지 않는다. 위의 증명은 **고정한** \(t\)에 대한 것이다. "모든 \(t\)에서 동시에 미분불가능(nowhere differentiable)"은 더 강한 정리(Paley–Wiener–Zygmund)이며 여기서는 증명하지 않는다.
:::
