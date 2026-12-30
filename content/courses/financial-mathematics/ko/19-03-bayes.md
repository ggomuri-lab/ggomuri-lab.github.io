:::thm Lemma 19.3
\(\phi_t\)가 \(\mathcal F_t\)-measurable이고 \(s\le t\)이면

$$
\mathbb E^{\mathbb Q}[\phi_t\mid\mathcal F_s]=\mathbb E\Big[\phi_t\frac{L_t}{L_s}\,\Big|\,\mathcal F_s\Big].
$$
:::

:::proof 보충 풀이
우변은 \(\mathcal F_s\)-measurable이다. \(A\in\mathcal F_s\)에 대해

$$
\int_A\mathbb E\Big[\phi_t\frac{L_t}{L_s}\,\Big|\,\mathcal F_s\Big]d\mathbb Q=\int_A\mathbb E[\phi_tL_t\mid\mathcal F_s]\,d\mathbb P=\int_A\phi_tL_t\,d\mathbb P=\int_A\phi_t\,d\mathbb Q .\quad∎
$$
:::

:::thm Corollary 19.4
1. \(\mathbb E^{\mathbb Q}[\phi_t]=\mathbb E[\phi_tL_t]\).
2. \(\mathbb E^{\mathbb Q}[1]=\int_\Omega L_t\,d\mathbb P=\mathbb E[L_t]=1\).
3. \(\mathbb E[L_t\mid\mathcal F_s]=L_s\)이므로 \(L_t\)는 martingale이다.
:::

:::thm Lemma 19.5
\(X_t=W_t+\theta t\)에 대해 (i) \(\mathbb E^{\mathbb Q}[X_t]=0\), (ii) \(\mathbb E^{\mathbb Q}[X_t^2]=t\).
:::

:::proof (i)
완전제곱식으로 \(\mathbb E[e^{-\theta W_t}]=e^{\theta^2t/2}\), \(\mathbb E[W_te^{-\theta W_t}]=-\theta t\,e^{\theta^2t/2}\)이다. Corollary 19.4에 의해

$$
\mathbb E^{\mathbb Q}[X_t]=\mathbb E[X_tL_t]=e^{-\frac12\theta^2t}\Big(e^{\frac12\theta^2t}(-\theta t)+\theta t\,e^{\frac12\theta^2t}\Big)=0 .
$$
:::

:::proof (ii)
또 \(\mathbb E[W_t^2e^{-\theta W_t}]=(t+\theta^2t^2)e^{\theta^2t/2}\)이다. 따라서

$$
\mathbb E^{\mathbb Q}[X_t^2]=\mathbb E\big[(W_t+\theta t)^2L_t\big]=(t+\theta^2t^2)-2\theta^2t^2+\theta^2t^2=t.\quad∎
$$
:::
