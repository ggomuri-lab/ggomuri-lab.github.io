---
chapter: Chapter 11. Harmonic Functions
title: 11.13 Nontangential Limits
---
:::def 11.21 Nontangential limits
A function \(F: \mathbb D\to\mathbb C\) has **nontangential limit** \(L\) at \(e^{i\theta}\in\mathbb T\) if for every \(\alpha\in(0,1)\),

$$
\lim_{z\to e^{i\theta},\ z\in\Omega_\alpha(e^{i\theta})}F(z)=L .
$$

This limit is denoted by \(F^*(e^{i\theta})=L\). (\(z\in\Omega_\alpha\) 조건이 없으면 성립이 깨질 수 있다.)
:::

:::def Recall (symmetric derivative)

$$
D\mu(e^{i\theta})=\lim_{\delta\to0}\frac{\mu(I_\delta(e^{i\theta}))}{\sigma(I_\delta)} .
$$
:::

:::thm Theorem 11.22
Let \(\mu\in M(\mathbb T)\), \(\mu\ge0\). If \(D\mu(e^{i\theta})=0\) for some \(e^{i\theta}\), then \(P[\mu]^*(e^{i\theta})=0\).
:::

:::proof 가까운 부분을 잘라낸 measure
Let \(\varepsilon>0\). There is \(\delta_0>0\) such that \(\mu(I_\delta)/\sigma(I_\delta)<\varepsilon\) for \(0<\delta\le\delta_0\). Let \(\mu_0(E)=\mu(E\cap I_{\delta_0}(e^{i\theta}))\) (restriction of \(\mu\)).

If \(\delta<\delta_0\), then \(I_\delta\subset I_{\delta_0}\), so \(\dfrac{\mu_0(I_\delta)}{\sigma(I_\delta)}=\dfrac{\mu(I_\delta)}{\sigma(I_\delta)}<\varepsilon\).

If \(\delta\ge\delta_0\), then \(\sigma(I_\delta)\ge\sigma(I_{\delta_0})\), so \(\dfrac{\mu_0(I_\delta)}{\sigma(I_\delta)}=\dfrac{\mu(I_{\delta_0})}{\sigma(I_\delta)}\le\dfrac{\mu(I_{\delta_0})}{\sigma(I_{\delta_0})}<\varepsilon\).

Therefore \(M\mu_0(e^{i\theta})\le\varepsilon\).
:::

:::proof 두 integral로 나누기
Let \(\alpha\in(0,1)\). By Theorem 11.20, \(c_\alpha N_\alpha P[\mu_0](e^{i\theta})\le M\mu_0(e^{i\theta})\le\varepsilon\). So for \(z\in\Omega_\alpha(e^{i\theta})\),

$$
\int_{I_{\delta_0}}P(z,e^{it})\,d\mu(e^{it})=P[\mu_0](z)\le N_\alpha P[\mu_0](e^{i\theta})\le\frac{\varepsilon}{c_\alpha}.
$$

Since the closure of \(\Omega_\alpha(e^{i\theta})\) meets \(\mathbb T\) only at \(e^{i\theta}\), \(\tau=\operatorname{dist}(\Omega_\alpha(e^{i\theta}),\ \mathbb T\setminus I_{\delta_0}(e^{i\theta}))>0\). Hence

$$
\int_{\mathbb T\setminus I_{\delta_0}}\frac{1-|z|^2}{|e^{it}-z|^2}\,d\mu\le\frac{1}{\tau^2}(1-|z|^2)\,\mu(\mathbb T)\to0\quad\text{as }z\to e^{i\theta}.
$$

Therefore

$$
\limsup_{z\to e^{i\theta},\,z\in\Omega_\alpha}P[\mu](z)\le\frac{\varepsilon}{c_\alpha}+0 .
$$

Since \(\varepsilon>0\) was arbitrary, \(P[\mu]^*(e^{i\theta})=0\). ∎
:::

:::note Recall: Lebesgue point
If \(f\in L^1(\mathbb T)\), then almost every \(e^{i\theta}\in\mathbb T\) is a **Lebesgue point** of \(f\):

$$
\lim_{\delta\to0}\frac{1}{\sigma(I_\delta)}\int_{I_\delta(e^{i\theta})}|f-f(e^{i\theta})|\,d\sigma=0
$$

(따라서 \(\dfrac{1}{\sigma(I_\delta)}\int_{I_\delta}f\,d\sigma\to f(e^{i\theta})\)). Also \(\mu(E)=\int_E|f-f(e^{i\theta})|\,d\sigma\) is a measure with \(D\mu=0\) at \(e^{i\theta}\).
:::

:::thm Theorem 11.23
If \(f\in L^1(\mathbb T)\), then \(P[f]^*=f\) a.e. on \(\mathbb T\).
:::

:::proof
Let \(e^{i\theta}\) be a Lebesgue point of \(f\) and \(\mu(E)=\int_E|f-f(e^{i\theta})|\,d\sigma\). Then \(D\mu(e^{i\theta})=0\), so \(P[\mu]^*(e^{i\theta})=0\) by 11.22. Now

$$
|P[f](z)-f(e^{i\theta})|=|P[f-f(e^{i\theta})](z)|\le P\big[|f-f(e^{i\theta})|\big](z)=P[\mu](z).
$$

Taking the nontangential limit gives \(P[f]^*(e^{i\theta})=f(e^{i\theta})\). ∎
:::

:::note Remark: Lebesgue 분해
Every \(\mu\in M(\mathbb T)\) has the form \(d\mu=f\,d\sigma+d\mu_s\) with \(f\in L^1(\mathbb T)\), \(\mu_s\perp\sigma\). Known: \(D|\mu_s|=0\) a.e. (Thm 7.13). Since \(|P[\mu_s]|\le P[|\mu_s|]\), Theorem 11.22 gives \(P[\mu_s]^*=0\) a.e. Hence, by 11.23,

$$
P[\mu]^*=P[f]^*+P[\mu_s]^*=f\qquad\text{a.e.}
$$
:::
