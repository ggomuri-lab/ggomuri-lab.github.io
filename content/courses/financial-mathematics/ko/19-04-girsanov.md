\(X_t=W_t+\theta t\)가 \(\mathbb Q\)에서 Brownian motion임을 보인다.

:::thm Lemma 19.6
모든 \(n\ge0\)에서 \(\mathbb E^{\mathbb Q}[X_t^n]=\mathbb E[W_t^n]\)이다.
:::

:::proof
\(\alpha\in\mathbb R\)에 대해

$$
\mathbb E^{\mathbb Q}[e^{\alpha X_t}]=\mathbb E\big[e^{\alpha(W_t+\theta t)}e^{-\theta W_t-\frac12\theta^2t}\big]=e^{\alpha\theta t-\frac12\theta^2t}\,\mathbb E[e^{(\alpha-\theta)W_t}]=e^{\frac12\alpha^2t}=\mathbb E[e^{\alpha W_t}].
$$

\(e^{\alpha X_t}\)를 power series로 전개하고 DCT를 쓰면 양변은 \(\alpha\)의 power series이다. 계수를 비교하면 된다. ∎
:::

:::thm Lemma 19.7
\(X_t\)는 \(\mathbb Q\)에서 martingale이다.
:::

:::proof
\(s<t\)에서 \(\mathbb E[W_tL_t\mid\mathcal F_s]=(W_s-\theta(t-s))\,L_s\)이다. Lemma 19.3에 의해

$$
\mathbb E^{\mathbb Q}[X_t\mid\mathcal F_s]=L_s^{-1}\,\mathbb E[(W_t+\theta t)L_t\mid\mathcal F_s]=(W_s-\theta(t-s))+\theta t=X_s.\quad∎
$$
:::

:::thm Lemma 19.8
\(X_t^2-t\)는 \(\mathbb Q\)에서 martingale이다.
:::

:::proof
\(s<t\)에서 \(\mathbb E[W_t^2L_t\mid\mathcal F_s]=\big[(t-s)+(W_s-\theta(t-s))^2\big]L_s\)이다. 따라서

$$
\mathbb E^{\mathbb Q}[X_t^2-t\mid\mathcal F_s]=\mathbb E[X_t^2L_tL_s^{-1}\mid\mathcal F_s]-t=(W_s+\theta s)^2-s=X_s^2-s.\quad∎
$$
:::

:::fix 교정
노트의 중간 식 우변은 \(\mathbb E^{\mathbb Q}[X_t^2L_tL_s^{-1}\mid\mathcal F_s]\)로 적혀 있는데, Lemma 19.3에 의해 \(\mathbb P\)에 대한 \(\mathbb E\)이다.
:::

:::thm 19.9 Girsanov's theorem
\(W_t\)를 \(\mathbb P\)에서의 Brownian motion, \(\theta\in\mathbb R\), \(X_t:=W_t+\theta t\)라 하고 \(\mathbb Q\)를 다음으로 정의한다.

$$
\frac{d\mathbb Q}{d\mathbb P}\Big|_{\mathcal F(t)}=e^{-\theta W_t-\frac12\theta^2t}\ (>0),\qquad 0\le t\le T.
$$

그러면 \(\mathbb P\)와 \(\mathbb Q\)는 equivalent이고 \(X_t\)는 \(\mathbb Q\)에서 Brownian motion이다.
:::

:::proof
density가 양수이므로 두 measure는 equivalent이다. Lemma 19.7, 19.8과 Lévy's characterization을 쓴다. ∎
:::
