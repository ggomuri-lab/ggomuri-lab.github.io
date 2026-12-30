:::ex The discrete stochastic integral (2.3): 항등식
:::

:::proof Shorter proof
\((W_n-W_{n-1})^2=1\)이므로 \(W_{n-1}(W_n-W_{n-1})=\tfrac12(W_n^2-W_{n-1}^2-1)\)이다. 더하면

$$
I_j=\tfrac12\big(W_j^2-j\big).
$$

따라서 \(I\)는 martingale \(M_j=W_j^2-j\)의 절반이다. ∎
:::

:::ex Theorem 3.3.2: mean value point가 필요 없다
:::

:::proof Shorter proof
\(M=\max|f'|\)이면 \(|f(t_i)-f(t_{i-1})|\le M(t_i-t_{i-1})\)이다. 따라서

$$
\sum_i\big[f(t_i)-f(t_{i-1})\big]^2\le M^2\,\|\Pi\|\,T\to0 .\quad∎
$$
:::

:::ex Quadratic variation a.s.: 더 약한 조건으로 충분하다
:::

:::proof Stronger result
\(\sum_i\|\Pi_i\|<\infty\)만 가정하자. Chebyshev's inequality에 의해 모든 \(\varepsilon>0\)에서

$$
\mathbb P\big(|Q_{\Pi_i}-T|>\varepsilon\big)\le\frac{2\|\Pi_i\|\,T}{\varepsilon^2},
$$

이고 이는 summable이다. Borel–Cantelli lemma에 의해 a.s. \(Q_{\Pi_i}\to T\)이다. 조건 \(i^2\|\Pi_i\|\to0\)은 \(\sum\|\Pi_i\|<\infty\)를 함의한다. ∎
:::

:::ex Theorem 4.1.3: 한 항씩 본다
:::

:::proof Shorter proof
각 \(M_i(t)=\alpha(t_i)\big(W(t_{i+1}\wedge t)-W(t_i\wedge t)\big)\)가 martingale임을 보이면 충분하다. \(s<t\)라 하자. \(s\ge t_i\)이면 \(\alpha(t_i)\)는 \(\mathcal F(s)\)-measurable이고 \(u\mapsto W(t_{i+1}\wedge u)\)는 martingale이므로 \(\mathbb E[M_i(t)\mid\mathcal F(s)]=M_i(s)\)이다. \(s<t_i\)이면 먼저 \(\mathcal F(t_i)\)로 조건을 걸면 결과는 \(0=M_i(s)\)이다. martingale의 합은 martingale이다. ∎
:::

:::ex Example 4.2.7: 모든 moment를 한 번에
:::

:::proof Shorter proof
\(\mathbb E[e^{uW(T)}]=e^{u^2T/2}\)이다. \(u^{2n}\)의 계수를 비교하면

$$
\mathbb E[W^{2n}(T)]=\frac{(2n)!}{2^n\,n!}\,T^n .
$$

\(n=2,3\)에서 \(3T^2\), \(15T^3\)이 된다. ∎
:::

:::ex Girsanov's theorem: Lévy 없이
:::

:::proof More direct proof
\(s<t\)에서 Lemma 19.3에 의해

$$
\mathbb E^{\mathbb Q}\big[e^{\alpha(X_t-X_s)}\mid\mathcal F_s\big]=\mathbb E\Big[e^{\alpha(W_t-W_s+\theta(t-s))}\frac{L_t}{L_s}\,\Big|\,\mathcal F_s\Big]=e^{\alpha^2(t-s)/2}.
$$

따라서 \(\mathbb Q\)에서 증분 \(X_t-X_s\)는 \(N(0,t-s)\)이고 \(\mathcal F_s\)와 independent이다. \(X_0=0\)이고 path가 continuous이므로 \(X\)는 Brownian motion이다. ∎
:::

:::ex The Black–Scholes formula by a change of measure
:::

:::proof Shorter proof
$$
e^{-rT}\mathbb E\big[(S(T)-K)^+\big]=e^{-rT}\mathbb E\big[S(T)\mathbf 1_{\{S(T)>K\}}\big]-Ke^{-rT}\,\mathbb P(S(T)>K).
$$

여기서 \(e^{-rT}S(T)=S(0)\,e^{\sigma W(T)-\sigma^2T/2}\)는 \(S(0)\)에 density \(d\mathbb Q/d\mathbb P\)를 곱한 것이다. Girsanov에 의해 \(\mathbb Q\)에서 \(W(T)-\sigma T\)는 \(N(0,T)\)이다. 따라서 첫 항은 \(S(0)\,\mathbb Q(S(T)>K)=S(0)N(d_+)\)이고 \(\mathbb P(S(T)>K)=N(d_-)\)이다. ∎
:::
