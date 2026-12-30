---
chapter: Chapter 11. Harmonic Functions
title: 11.12 Nontangential Regions and Maximal Functions
---
:::def Definition (arc)

$$
I_\delta(e^{it})=\{e^{i\theta}\in\mathbb T: \ |e^{it}-e^{i\theta}|<\delta\}.
$$
:::

:::def Definition (nontangential approach region)
For \(0<\alpha<1\), \(\Omega_\alpha(e^{it})\) is the **convex hull** of \(D(0;\alpha)\) and \(e^{it}\) (두 set을 포함하는 가장 작은 convex set; 열린 region으로 잡는다).
:::

:::note Note
\(\Omega_\alpha(e^{it})=e^{it}\,\Omega_\alpha(1)\) (\(e^{it}\)가 vertex). vertex에서의 벌어진 angle을 \(\theta_\alpha\)라 하면 \(\sin(\theta_\alpha/2)=\alpha\)이고, \(\Omega_\alpha(1)\)에서 \(\dfrac{|z-|z||}{1-|z|}\)는 bounded다:

$$
\frac{|z-|z||}{1-|z|}\le\gamma_\alpha\qquad(z\in\Omega_\alpha(1)).
$$
:::

:::fix 교정
노트는 이 constant을 \(\tan(\theta_\alpha/2)\)로 잡았다. vertex 근처에서는 그 값에 가깝지만 region 전체에서는 성립하지 않는다(예: \(z\)가 \(-\alpha\)에 가까우면 비는 \(2\alpha/(1-\alpha)\)에 가깝고 \(\tan(\theta_\alpha/2)=\alpha/\sqrt{1-\alpha^2}\)보다 크다). \(\alpha\)에만 의존하는 어떤 constant \(\gamma_\alpha\)가 있다는 것으로 충분하다.
:::

:::def Definition 11.19 (maximal functions)
(1) **Hardy–Littlewood maximal function.** For \(\mu\in M(\mathbb T)\), with \(\sigma\) the Lebesgue measure on \(\mathbb T\) \((d\sigma=dt/2\pi)\),

$$
M\mu(e^{it})=\sup_{\delta>0}\frac{|\mu|(I_\delta(e^{it}))}{\sigma(I_\delta)}
$$

(\(\sigma(I_\delta)\)는 center에 무관하다).

(2) **Nontangential maximal function.** For \(u\in C(\mathbb D)\),

$$
N_\alpha u(e^{it})=\sup\{|u(z)|:\ z\in\Omega_\alpha(e^{it})\}.
$$

(3) **Radial maximal function.**

$$
M_{\text{rad}}u(e^{it})=\sup_{0\le r<1}|u(re^{it})| .
$$
:::

:::note Note
- **Hardy–Littlewood maximal inequality** (Chap. 7, Thm 7.4): \(\sigma\{M\mu>\lambda\}\le\dfrac{3}{\lambda}\|\mu\|\).
- \(N_\alpha u\) is lower semicontinuous: \(N_\alpha u(e^{it})>\lambda\)이면 \(\theta\approx t\)에서도 \(N_\alpha u(e^{i\theta})>\lambda\). \(M_{\text{rad}}u\)도 같은 이유로 LSC (\(u\in C(\mathbb D)\)).
- Clearly \(M_{\text{rad}}u\le N_\alpha u\).
:::

:::fix 교정
노트의 (3)은 sup을 \(z\in\Omega_\alpha(e^{it})\)에서 잡는 것으로 적혀 있다. radial maximal function은 radius \(\{re^{it}\}\) 위의 sup이다.
:::

:::thm Theorem 11.20
Let \(0<\alpha<1\). There is \(c_\alpha>0\) such that for all \(\mu\in M(\mathbb T)\), \(\mu\ge0\),

$$
c_\alpha\,N_\alpha P[\mu]\le M_{\text{rad}}P[\mu]\le M\mu\qquad\text{on }\mathbb T .
$$
:::

Let \(u=P[\mu]\). It suffices to prove the inequalities at \(1\) (otherwise consider \(\mu_\theta(E)=\mu(e^{i\theta}E)\)).

:::proof 왼쪽 inequality
For \(z\in\Omega_\alpha(1)\),

$$
|e^{it}-|z||\le|e^{it}-z|+|z-|z||\le|e^{it}-z|+\gamma_\alpha(1-|z|)\le(1+\gamma_\alpha)|e^{it}-z|
$$

(\(\because|e^{it}-z|\ge1-|z|\), inverse triangle inequality). Hence

$$
P(z,e^{it})=\frac{1-|z|^2}{|e^{it}-z|^2}\le(1+\gamma_\alpha)^2\,\frac{1-|z|^2}{|e^{it}-|z||^2}=(1+\gamma_\alpha)^2P(|z|,e^{it}).
$$

Integrating \(d\mu(e^{it})\),

$$
P[\mu](z)\le(1+\gamma_\alpha)^2P[\mu](|z|)\le(1+\gamma_\alpha)^2M_{\text{rad}}P[\mu](1)
$$

(우side는 \(z\)의 radius에만 의존한다). Taking \(\sup_{z\in\Omega_\alpha(1)}\) gives the left inequality with \(c_\alpha=(1+\gamma_\alpha)^{-2}\).
:::

:::proof 오른쪽 inequality: step function
Fix \(r\in(0,1)\). Recall \(P(r,e^{it})=\dfrac{1-r^2}{1-2r\cos t+r^2}\): \(t\)에 대해 even function이고 \([0,\pi]\)에서 감소하며 maximum는 \(\dfrac{1+r}{1-r}\). Given \(n\), choose arcs \(I_1\subset I_2\subset\dots\subset I_n=\mathbb T\) centered at \(1\) and heights \(h_1\ge h_2\ge\dots\ge h_n\) (커널 그래프를 가로 띠로 자른 계단), and let

$$
k_n=\sum_{j=1}^{n}(h_j-h_{j+1})\,\chi_{I_j}\qquad(h_{n+1}=0).
$$

Then

$$
\int_{\mathbb T}k_n\,d\mu=\sum_{j=1}^{n}(h_j-h_{j+1})\,\mu(I_j)=\sum_{j=1}^{n}(h_j-h_{j+1})\,\sigma(I_j)\,\frac{\mu(I_j)}{\sigma(I_j)}
$$

$$
\le M\mu(1)\sum_{j=1}^{n}(h_j-h_{j+1})\,\sigma(I_j)=M\mu(1)\int_{\mathbb T}k_n\,d\sigma .
$$

Take \(k_n\rightrightarrows P(r,e^{it})\). By uniform convergence,

$$
P[\mu](r)\le M\mu(1)\,P[\sigma](r)=M\mu(1)\qquad\forall r\in(0,1),
$$

since \(P[\sigma]=\int P\,d\sigma=1\). Taking \(\sup_r\) gives \(M_{\text{rad}}P[\mu](1)\le M\mu(1)\). ∎
:::
