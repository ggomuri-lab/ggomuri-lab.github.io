martingale은 공평한 게임의 모델이다. \(\mathcal F_0\subset\mathcal F_1\subset\cdots\)를 filtration이라 하고, \(\mathcal F_k\)는 \(k\)번째 경기 후 경기자가 얻을 수 있는 정보, \(X_k\)는 \(k\)번째 경기 후 경기자의 보유 자산이라 하자. 그러면 \(\mathbb E[X_{k+1}\mid\mathcal F_k]\)는 \(k\)번째 경기까지의 data를 가지고 \(k+1\)번째 경기 후를 기대하는 자산이다. 만약

$$
\mathbb E[X_{k+1}\mid\mathcal F_k]=X_k,
$$

이면 **공평한** 게임이라고 생각한다. 이것이 martingale의 성질이다: 미래 시점의 기댓값이 과거의 history와 상관없이 현재 값과 같다.

:::def Adapted
각 \(X_i\)가 \(\mathcal F_i\)-measurable이면 \(\{X_i\}_{i\in I}\)는 filtration \(\{\mathcal F_i\}\)에 **adapted**라고 한다.
:::

:::def 2.3.1 Martingale (discrete)
\(\{X_n\}\)이 \(\{\mathcal F_n\}\)에 adapted라 하자. 다음을 만족하면 **martingale**이다.

1. 모든 \(n\)에서 \(X_n\in L^1(\Omega)\),
2. \(\mathbb E[X_{n+1}\mid\mathcal F_n]=X_n\).
:::

:::note Expectation is constant
\(X\in L^1(\Omega)\)이고 \(\mathcal G\)가 sub-\(\sigma\)-algebra이면, \(\Omega\in\mathcal G\)이므로 \(\mathbb E\big[\mathbb E[X\mid\mathcal G]\big]=\mathbb E[X]\)이다. 따라서 martingale에서는

$$
\mathbb E[X_{n+1}]=\mathbb E\big[\mathbb E[X_{n+1}\mid\mathcal F_n]\big]=\mathbb E[X_n]=\cdots=\mathbb E[X_0].
$$
:::

:::ex Simple random walk
\(\xi_i\)가 \(\mathbb P(\xi_i=1)=\mathbb P(\xi_i=-1)=\frac12\)인 i.i.d., \(W_0=0\), \(W_n=\sum_{i=1}^{n}\xi_i\), \(\mathcal F_n=\sigma(\xi_1,\dots,\xi_n)\)라 하자. \(W_n\)이 martingale임을 보여라.
:::

:::proof
\(\mathbb E[\xi_i]=1\cdot\frac12+(-1)\cdot\frac12=0\)이고 \(W_n\)은 \(\mathcal F_n\)-measurable이다. \(\xi_{n+1}\)은 \(\mathcal F_n\)과 independent이므로

$$
\mathbb E[W_{n+1}\mid\mathcal F_n]=\mathbb E[W_n\mid\mathcal F_n]+\mathbb E[\xi_{n+1}\mid\mathcal F_n]=W_n+\mathbb E[\xi_{n+1}]=W_n.\quad∎
$$
:::

:::ex The square of the random walk
\(M_n:=W_n^2-n\)이 martingale임을 보여라.
:::

:::proof
$$
\mathbb E[W_{n+1}^2\mid\mathcal F_n]=\mathbb E[W_n^2+2W_n\xi_{n+1}+\xi_{n+1}^2\mid\mathcal F_n]=W_n^2+2W_n\,\mathbb E[\xi_{n+1}]+\mathbb E[\xi_{n+1}^2]=W_n^2+1,
$$

여기서 \(\mathbb E[\xi_{n+1}^2]=\operatorname{Var}(\xi_{n+1})=1\)이다. 따라서

$$
\mathbb E[M_{n+1}\mid\mathcal F_n]=\mathbb E[W_{n+1}^2\mid\mathcal F_n]-(n+1)=W_n^2-n=M_n.\quad∎
$$
:::

:::ex A discrete stochastic integral
\(I_0=0\), \(I_j:=\sum_{n=1}^{j}W_{n-1}(W_n-W_{n-1})\)라 하자. \(I_j\)가 martingale임을 보여라.
:::

:::proof
\(I_{j+1}=I_j+W_j(W_{j+1}-W_j)\)이고 \(I_j\)는 \(\mathcal F_j\)-measurable이다. \(W\)가 martingale이므로

$$
\mathbb E[I_{j+1}\mid\mathcal F_j]=I_j+W_j\,\mathbb E[W_{j+1}\mid\mathcal F_j]-W_j^2=I_j+W_j^2-W_j^2=I_j.\quad∎
$$
:::
