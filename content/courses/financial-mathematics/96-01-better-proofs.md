---
chapter: Review Notes
title: Better Proofs
---
:::ex The discrete stochastic integral (2.3): an identity
:::

:::proof Shorter proof
Since \((W_n-W_{n-1})^2=1\), we have \(W_{n-1}(W_n-W_{n-1})=\tfrac12(W_n^2-W_{n-1}^2-1)\). Summing,

$$
I_j=\tfrac12\big(W_j^2-j\big).
$$

So \(I\) is half of the martingale \(M_j=W_j^2-j\). ∎
:::

:::ex Theorem 3.3.2: no mean value points needed
:::

:::proof Shorter proof
With \(M=\max|f'|\), \(|f(t_i)-f(t_{i-1})|\le M(t_i-t_{i-1})\). Hence

$$
\sum_i\big[f(t_i)-f(t_{i-1})\big]^2\le M^2\,\|\Pi\|\,T\to0 .\quad∎
$$
:::

:::ex Quadratic variation a.s.: a weaker condition suffices
:::

:::proof Stronger result
Assume only \(\sum_i\|\Pi_i\|<\infty\). By Chebyshev's inequality, for every \(\varepsilon>0\),

$$
\mathbb P\big(|Q_{\Pi_i}-T|>\varepsilon\big)\le\frac{2\|\Pi_i\|\,T}{\varepsilon^2},
$$

which is summable. By the Borel–Cantelli lemma \(Q_{\Pi_i}\to T\) a.s. The condition \(i^2\|\Pi_i\|\to0\) implies \(\sum\|\Pi_i\|<\infty\). ∎
:::

:::ex Theorem 4.1.3: one term at a time
:::

:::proof Shorter proof
It suffices that each \(M_i(t)=\alpha(t_i)\big(W(t_{i+1}\wedge t)-W(t_i\wedge t)\big)\) is a martingale. Let \(s<t\). If \(s\ge t_i\), \(\alpha(t_i)\) is \(\mathcal F(s)\)-measurable and \(u\mapsto W(t_{i+1}\wedge u)\) is a martingale, so \(\mathbb E[M_i(t)\mid\mathcal F(s)]=M_i(s)\). If \(s<t_i\), condition first on \(\mathcal F(t_i)\): the result is \(0=M_i(s)\). A sum of martingales is a martingale. ∎
:::

:::ex Example 4.2.7: all moments at once
:::

:::proof Shorter proof
\(\mathbb E[e^{uW(T)}]=e^{u^2T/2}\). Comparing the coefficients of \(u^{2n}\),

$$
\mathbb E[W^{2n}(T)]=\frac{(2n)!}{2^n\,n!}\,T^n .
$$

For \(n=2,3\) this gives \(3T^2\) and \(15T^3\). ∎
:::

:::ex Girsanov's theorem: without Lévy
:::

:::proof More direct proof
For \(s<t\), by Lemma 19.3,

$$
\mathbb E^{\mathbb Q}\big[e^{\alpha(X_t-X_s)}\mid\mathcal F_s\big]=\mathbb E\Big[e^{\alpha(W_t-W_s+\theta(t-s))}\frac{L_t}{L_s}\,\Big|\,\mathcal F_s\Big]=e^{\alpha^2(t-s)/2}.
$$

So under \(\mathbb Q\) the increment \(X_t-X_s\) is \(N(0,t-s)\) and independent of \(\mathcal F_s\). With \(X_0=0\) and continuous paths, \(X\) is a Brownian motion. ∎
:::

:::ex The Black–Scholes formula by a change of measure
:::

:::proof Shorter proof
$$
e^{-rT}\mathbb E\big[(S(T)-K)^+\big]=e^{-rT}\mathbb E\big[S(T)\mathbf 1_{\{S(T)>K\}}\big]-Ke^{-rT}\,\mathbb P(S(T)>K).
$$

Here \(e^{-rT}S(T)=S(0)\,e^{\sigma W(T)-\sigma^2T/2}\) is \(S(0)\) times a density \(d\mathbb Q/d\mathbb P\). By Girsanov, \(W(T)-\sigma T\) is normal \(N(0,T)\) under \(\mathbb Q\). So the first term is \(S(0)\,\mathbb Q(S(T)>K)=S(0)N(d_+)\), and \(\mathbb P(S(T)>K)=N(d_-)\). ∎
:::
