---
chapter: Chapter 19. Girsanov's Theorem
title: 19.4 Girsanov's Theorem
---
We show that \(X_t=W_t+\theta t\) is a Brownian motion under \(\mathbb Q\).

:::thm Lemma 19.6
For all \(n\ge0\), \(\mathbb E^{\mathbb Q}[X_t^n]=\mathbb E[W_t^n]\).
:::

:::proof
For \(\alpha\in\mathbb R\),

$$
\mathbb E^{\mathbb Q}[e^{\alpha X_t}]=\mathbb E\big[e^{\alpha(W_t+\theta t)}e^{-\theta W_t-\frac12\theta^2t}\big]=e^{\alpha\theta t-\frac12\theta^2t}\,\mathbb E[e^{(\alpha-\theta)W_t}]=e^{\frac12\alpha^2t}=\mathbb E[e^{\alpha W_t}].
$$

Expanding \(e^{\alpha X_t}\) in its power series and using the DCT, both sides are power series in \(\alpha\). Comparing coefficients gives the claim. ∎
:::

:::thm Lemma 19.7
\(X_t\) is a martingale under \(\mathbb Q\).
:::

:::proof
For \(s<t\), \(\mathbb E[W_tL_t\mid\mathcal F_s]=(W_s-\theta(t-s))\,L_s\). By Lemma 19.3,

$$
\mathbb E^{\mathbb Q}[X_t\mid\mathcal F_s]=L_s^{-1}\,\mathbb E[(W_t+\theta t)L_t\mid\mathcal F_s]=(W_s-\theta(t-s))+\theta t=X_s.\quad∎
$$
:::

:::thm Lemma 19.8
\(X_t^2-t\) is a martingale under \(\mathbb Q\).
:::

:::proof
For \(s<t\), \(\mathbb E[W_t^2L_t\mid\mathcal F_s]=\big[(t-s)+(W_s-\theta(t-s))^2\big]L_s\). Hence

$$
\mathbb E^{\mathbb Q}[X_t^2-t\mid\mathcal F_s]=\mathbb E[X_t^2L_tL_s^{-1}\mid\mathcal F_s]-t=(W_s+\theta s)^2-s=X_s^2-s.\quad∎
$$
:::

:::fix 교정
노트의 중간 식 우변은 \(\mathbb E^{\mathbb Q}[X_t^2L_tL_s^{-1}\mid\mathcal F_s]\)로 적혀 있는데, Lemma 19.3에 의해 \(\mathbb P\)에 대한 \(\mathbb E\)이다.
:::

:::thm 19.9 Girsanov's theorem
Let \(W_t\) be a Brownian motion under \(\mathbb P\), \(\theta\in\mathbb R\), \(X_t:=W_t+\theta t\), and define \(\mathbb Q\) by

$$
\frac{d\mathbb Q}{d\mathbb P}\Big|_{\mathcal F(t)}=e^{-\theta W_t-\frac12\theta^2t}\ (>0),\qquad 0\le t\le T.
$$

Then \(\mathbb P\) and \(\mathbb Q\) are equivalent and \(X_t\) is a Brownian motion under \(\mathbb Q\).
:::

:::proof
The density is positive, so the measures are equivalent. Use Lemmas 19.7 and 19.8 and Lévy's characterization. ∎
:::
