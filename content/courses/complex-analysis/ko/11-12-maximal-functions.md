:::def Definition (arc)

$$
I_\delta(e^{it})=\{e^{i\theta}\in\mathbb T: \ |e^{it}-e^{i\theta}|<\delta\}.
$$
:::

:::def Definition (nontangential approach region)
\(0<\alpha<1\)에 대해 \(\Omega_\alpha(e^{it})\)는 \(D(0;\alpha)\)와 \(e^{it}\)의 **convex hull**이다 (두 set을 포함하는 가장 작은 convex set; 열린 region으로 잡는다).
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
(1) **Hardy–Littlewood maximal function.** \(\mu\in M(\mathbb T)\)와 \(\mathbb T\) 위의 Lebesgue measure \(\sigma\) \((d\sigma=dt/2\pi)\)에 대해

$$
M\mu(e^{it})=\sup_{\delta>0}\frac{|\mu|(I_\delta(e^{it}))}{\sigma(I_\delta)}
$$

(\(\sigma(I_\delta)\)는 center에 무관하다).

(2) **Nontangential maximal function.** \(u\in C(\mathbb D)\)에 대해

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
- \(N_\alpha u\)는 lower semicontinuous이다: \(N_\alpha u(e^{it})>\lambda\)이면 \(\theta\approx t\)에서도 \(N_\alpha u(e^{i\theta})>\lambda\). \(M_{\text{rad}}u\)도 같은 이유로 LSC (\(u\in C(\mathbb D)\)).
- 분명히 \(M_{\text{rad}}u\le N_\alpha u\).
:::

:::fix 교정
노트의 (3)은 sup을 \(z\in\Omega_\alpha(e^{it})\)에서 잡는 것으로 적혀 있다. radial maximal function은 radius \(\{re^{it}\}\) 위의 sup이다.
:::

:::thm Theorem 11.20
\(0<\alpha<1\)이라 하자. \(c_\alpha>0\)이 있어 모든 \(\mu\in M(\mathbb T)\), \(\mu\ge0\)에 대해

$$
c_\alpha\,N_\alpha P[\mu]\le M_{\text{rad}}P[\mu]\le M\mu\qquad\text{on }\mathbb T .
$$
:::

\(u=P[\mu]\)라 하자. \(1\)에서 inequality를 보이면 충분하다 (아니면 \(\mu_\theta(E)=\mu(e^{i\theta}E)\)를 본다).

:::proof 왼쪽 inequality
\(z\in\Omega_\alpha(1)\)에 대해

$$
|e^{it}-|z||\le|e^{it}-z|+|z-|z||\le|e^{it}-z|+\gamma_\alpha(1-|z|)\le(1+\gamma_\alpha)|e^{it}-z|
$$

(\(\because|e^{it}-z|\ge1-|z|\), inverse triangle inequality). 따라서

$$
P(z,e^{it})=\frac{1-|z|^2}{|e^{it}-z|^2}\le(1+\gamma_\alpha)^2\,\frac{1-|z|^2}{|e^{it}-|z||^2}=(1+\gamma_\alpha)^2P(|z|,e^{it}).
$$

\(d\mu(e^{it})\)로 integrate하면

$$
P[\mu](z)\le(1+\gamma_\alpha)^2P[\mu](|z|)\le(1+\gamma_\alpha)^2M_{\text{rad}}P[\mu](1)
$$

(우side는 \(z\)의 radius에만 의존한다). \(\sup_{z\in\Omega_\alpha(1)}\)을 취하면 \(c_\alpha=(1+\gamma_\alpha)^{-2}\)로 왼쪽 inequality를 얻는다.
:::

:::proof 오른쪽 inequality: step function
\(r\in(0,1)\)를 고정한다. \(P(r,e^{it})=\dfrac{1-r^2}{1-2r\cos t+r^2}\)를 떠올리자: \(t\)에 대해 even function이고 \([0,\pi]\)에서 감소하며 maximum는 \(\dfrac{1+r}{1-r}\)이다. \(n\)이 주어지면 \(1\)을 center로 하는 arc \(I_1\subset I_2\subset\dots\subset I_n=\mathbb T\)와 높이 \(h_1\ge h_2\ge\dots\ge h_n\)을 택하고 (커널 그래프를 가로 띠로 자른 계단), 다음과 같이 두자.

$$
k_n=\sum_{j=1}^{n}(h_j-h_{j+1})\,\chi_{I_j}\qquad(h_{n+1}=0).
$$

그러면

$$
\int_{\mathbb T}k_n\,d\mu=\sum_{j=1}^{n}(h_j-h_{j+1})\,\mu(I_j)=\sum_{j=1}^{n}(h_j-h_{j+1})\,\sigma(I_j)\,\frac{\mu(I_j)}{\sigma(I_j)}
$$

$$
\le M\mu(1)\sum_{j=1}^{n}(h_j-h_{j+1})\,\sigma(I_j)=M\mu(1)\int_{\mathbb T}k_n\,d\sigma .
$$

\(k_n\rightrightarrows P(r,e^{it})\)가 되게 잡는다. uniform convergence에 의해

$$
P[\mu](r)\le M\mu(1)\,P[\sigma](r)=M\mu(1)\qquad\forall r\in(0,1),
$$

(\(P[\sigma]=\int P\,d\sigma=1\)). \(\sup_r\)을 취하면 \(M_{\text{rad}}P[\mu](1)\le M\mu(1)\)이다. ∎
:::
