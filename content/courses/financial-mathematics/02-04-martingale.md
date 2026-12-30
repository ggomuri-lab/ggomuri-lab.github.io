---
chapter: Chapter 2. Conditional Expectation and Martingale
title: 2.3 Martingale
---
A martingale is a model of a fair game. Let \(\mathcal F_0\subset\mathcal F_1\subset\cdots\) be a filtration, where \(\mathcal F_k\) is the information available to the player after the \(k\)-th game, and let \(X_k\) be the player's wealth after the \(k\)-th game. Then \(\mathbb E[X_{k+1}\mid\mathcal F_k]\) is the wealth the player expects after game \(k+1\), given the data up to game \(k\). If

$$
\mathbb E[X_{k+1}\mid\mathcal F_k]=X_k,
$$

the game is regarded as **fair**. This is the martingale property: the expected value at a future time, whatever the past history, equals the present value.

:::def Adapted
\(\{X_i\}_{i\in I}\) is **adapted** to the filtration \(\{\mathcal F_i\}\) if each \(X_i\) is \(\mathcal F_i\)-measurable.
:::

:::def 2.3.1 Martingale (discrete)
Let \(\{X_n\}\) be adapted to \(\{\mathcal F_n\}\). It is a **martingale** if

1. \(X_n\in L^1(\Omega)\) for all \(n\),
2. \(\mathbb E[X_{n+1}\mid\mathcal F_n]=X_n\).
:::

:::note Expectation is constant
If \(X\in L^1(\Omega)\) and \(\mathcal G\) is a sub-\(\sigma\)-algebra, then \(\mathbb E\big[\mathbb E[X\mid\mathcal G]\big]=\mathbb E[X]\), because \(\Omega\in\mathcal G\). Hence for a martingale

$$
\mathbb E[X_{n+1}]=\mathbb E\big[\mathbb E[X_{n+1}\mid\mathcal F_n]\big]=\mathbb E[X_n]=\cdots=\mathbb E[X_0].
$$
:::

:::ex Simple random walk
Let \(\xi_i\) be i.i.d. with \(\mathbb P(\xi_i=1)=\mathbb P(\xi_i=-1)=\frac12\), \(W_0=0\), \(W_n=\sum_{i=1}^{n}\xi_i\), and \(\mathcal F_n=\sigma(\xi_1,\dots,\xi_n)\). Show that \(W_n\) is a martingale.
:::

:::proof
\(\mathbb E[\xi_i]=1\cdot\frac12+(-1)\cdot\frac12=0\), and \(W_n\) is \(\mathcal F_n\)-measurable. Since \(\xi_{n+1}\) is independent of \(\mathcal F_n\),

$$
\mathbb E[W_{n+1}\mid\mathcal F_n]=\mathbb E[W_n\mid\mathcal F_n]+\mathbb E[\xi_{n+1}\mid\mathcal F_n]=W_n+\mathbb E[\xi_{n+1}]=W_n.\quad∎
$$
:::

:::ex The square of the random walk
Show that \(M_n:=W_n^2-n\) is a martingale.
:::

:::proof
$$
\mathbb E[W_{n+1}^2\mid\mathcal F_n]=\mathbb E[W_n^2+2W_n\xi_{n+1}+\xi_{n+1}^2\mid\mathcal F_n]=W_n^2+2W_n\,\mathbb E[\xi_{n+1}]+\mathbb E[\xi_{n+1}^2]=W_n^2+1,
$$

since \(\mathbb E[\xi_{n+1}^2]=\operatorname{Var}(\xi_{n+1})=1\). Therefore

$$
\mathbb E[M_{n+1}\mid\mathcal F_n]=\mathbb E[W_{n+1}^2\mid\mathcal F_n]-(n+1)=W_n^2-n=M_n.\quad∎
$$
:::

:::ex A discrete stochastic integral
Let \(I_0=0\) and \(I_j:=\sum_{n=1}^{j}W_{n-1}(W_n-W_{n-1})\). Show that \(I_j\) is a martingale.
:::

:::proof
\(I_{j+1}=I_j+W_j(W_{j+1}-W_j)\), and \(I_j\) is \(\mathcal F_j\)-measurable. Since \(W\) is a martingale,

$$
\mathbb E[I_{j+1}\mid\mathcal F_j]=I_j+W_j\,\mathbb E[W_{j+1}\mid\mathcal F_j]-W_j^2=I_j+W_j^2-W_j^2=I_j.\quad∎
$$
:::
