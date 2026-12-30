:::def 11.21 Nontangential limits
function \(F: \mathbb D\to\mathbb C\)가 모든 \(\alpha\in(0,1)\)에 대해

$$
\lim_{z\to e^{i\theta},\ z\in\Omega_\alpha(e^{i\theta})}F(z)=L .
$$

이면 \(e^{i\theta}\in\mathbb T\)에서 **nontangential limit** \(L\)을 갖는다고 한다. 이를 \(F^*(e^{i\theta})=L\)로 쓴다. (\(z\in\Omega_\alpha\) 조건이 없으면 성립이 깨질 수 있다.)
:::

:::def Recall (symmetric derivative)

$$
D\mu(e^{i\theta})=\lim_{\delta\to0}\frac{\mu(I_\delta(e^{i\theta}))}{\sigma(I_\delta)} .
$$
:::

:::thm Theorem 11.22
\(\mu\in M(\mathbb T)\), \(\mu\ge0\)이라 하자. 어떤 \(e^{i\theta}\)에서 \(D\mu(e^{i\theta})=0\)이면 \(P[\mu]^*(e^{i\theta})=0\)이다.
:::

:::proof 가까운 부분을 잘라낸 measure
\(\varepsilon>0\)이라 하자. \(0<\delta\le\delta_0\)에서 \(\mu(I_\delta)/\sigma(I_\delta)<\varepsilon\)인 \(\delta_0>0\)가 있다. \(\mu_0(E)=\mu(E\cap I_{\delta_0}(e^{i\theta}))\) (\(\mu\)의 restriction)라 하자.

\(\delta<\delta_0\)이면 \(I_\delta\subset I_{\delta_0}\)이므로 \(\dfrac{\mu_0(I_\delta)}{\sigma(I_\delta)}=\dfrac{\mu(I_\delta)}{\sigma(I_\delta)}<\varepsilon\).

\(\delta\ge\delta_0\)이면 \(\sigma(I_\delta)\ge\sigma(I_{\delta_0})\)이므로 \(\dfrac{\mu_0(I_\delta)}{\sigma(I_\delta)}=\dfrac{\mu(I_{\delta_0})}{\sigma(I_\delta)}\le\dfrac{\mu(I_{\delta_0})}{\sigma(I_{\delta_0})}<\varepsilon\).

따라서 \(M\mu_0(e^{i\theta})\le\varepsilon\)이다.
:::

:::proof 두 integral로 나누기
\(\alpha\in(0,1)\)라 하자. Theorem 11.20에 의해 \(c_\alpha N_\alpha P[\mu_0](e^{i\theta})\le M\mu_0(e^{i\theta})\le\varepsilon\)이다. 따라서 \(z\in\Omega_\alpha(e^{i\theta})\)에서

$$
\int_{I_{\delta_0}}P(z,e^{it})\,d\mu(e^{it})=P[\mu_0](z)\le N_\alpha P[\mu_0](e^{i\theta})\le\frac{\varepsilon}{c_\alpha}.
$$

\(\Omega_\alpha(e^{i\theta})\)의 closure는 \(\mathbb T\)와 \(e^{i\theta}\)에서만 만나므로 \(\tau=\operatorname{dist}(\Omega_\alpha(e^{i\theta}),\ \mathbb T\setminus I_{\delta_0}(e^{i\theta}))>0\)이다. 그러므로

$$
\int_{\mathbb T\setminus I_{\delta_0}}\frac{1-|z|^2}{|e^{it}-z|^2}\,d\mu\le\frac{1}{\tau^2}(1-|z|^2)\,\mu(\mathbb T)\to0\quad\text{as }z\to e^{i\theta}.
$$

따라서

$$
\limsup_{z\to e^{i\theta},\,z\in\Omega_\alpha}P[\mu](z)\le\frac{\varepsilon}{c_\alpha}+0 .
$$

\(\varepsilon>0\)은 임의였으므로 \(P[\mu]^*(e^{i\theta})=0\)이다. ∎
:::

:::note Recall: Lebesgue point
\(f\in L^1(\mathbb T)\)이면 거의 모든 \(e^{i\theta}\in\mathbb T\)는 \(f\)의 **Lebesgue point**이다:

$$
\lim_{\delta\to0}\frac{1}{\sigma(I_\delta)}\int_{I_\delta(e^{i\theta})}|f-f(e^{i\theta})|\,d\sigma=0
$$

(따라서 \(\dfrac{1}{\sigma(I_\delta)}\int_{I_\delta}f\,d\sigma\to f(e^{i\theta})\)). 또한 \(\mu(E)=\int_E|f-f(e^{i\theta})|\,d\sigma\)는 \(e^{i\theta}\)에서 \(D\mu=0\)인 measure이다.
:::

:::thm Theorem 11.23
\(f\in L^1(\mathbb T)\)이면 \(\mathbb T\)에서 \(P[f]^*=f\) a.e.이다.
:::

:::proof
\(e^{i\theta}\)를 \(f\)의 Lebesgue point, \(\mu(E)=\int_E|f-f(e^{i\theta})|\,d\sigma\)라 하자. 그러면 \(D\mu(e^{i\theta})=0\)이므로 11.22에 의해 \(P[\mu]^*(e^{i\theta})=0\)이다. 이제

$$
|P[f](z)-f(e^{i\theta})|=|P[f-f(e^{i\theta})](z)|\le P\big[|f-f(e^{i\theta})|\big](z)=P[\mu](z).
$$

nontangential limit을 취하면 \(P[f]^*(e^{i\theta})=f(e^{i\theta})\)이다. ∎
:::

:::note Remark: Lebesgue 분해
모든 \(\mu\in M(\mathbb T)\)는 \(f\in L^1(\mathbb T)\), \(\mu_s\perp\sigma\)로 \(d\mu=f\,d\sigma+d\mu_s\) 꼴이다. Known: \(D|\mu_s|=0\) a.e. (Thm 7.13). \(|P[\mu_s]|\le P[|\mu_s|]\)이므로 Theorem 11.22에 의해 \(P[\mu_s]^*=0\) a.e.이다. 따라서 11.23에 의해

$$
P[\mu]^*=P[f]^*+P[\mu_s]^*=f\qquad\text{a.e.}
$$
:::
