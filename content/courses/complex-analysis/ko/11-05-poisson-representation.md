:::thm Lemma
\(u\in h(\mathbb D)\cap C(\bar{\mathbb D})\)이고 \(\mathbb T\)에서 \(u=0\)이라 하자. 그러면 \(\mathbb D\)에서 \(u\equiv0\)이다.
:::

:::proof
WLOG \(u\)는 real. 어떤 \(z_0\in\mathbb D\)에서 \(u(z_0)\ne0\)이라 하자. WLOG \(u(z_0)>0\) (필요하면 \(-u\)를 쓴다). \(u(z_0)>\varepsilon>0\)인 \(\varepsilon\)을 택하고 다음과 같이 두자.

$$
g(z)=u(z)+\varepsilon|z|^2 .
$$

그러면 \(g\in C(\bar{\mathbb D})\), \(\mathbb T\)에서 \(g=\varepsilon\)이고 \(g(z_0)=u(z_0)+\varepsilon|z_0|^2\ge u(z_0)>\varepsilon\)이다. boundary에서는 값이 \(\varepsilon\)인데 속에 \(\varepsilon\)보다 큰 값이 있으므로, \(g\)는 어떤 \(z_1\in\mathbb D\)에서 maximum을 갖는다 (compactness가 존재를 보장).

따라서 \(g_{xx}(z_1)\le0\), \(g_{yy}(z_1)\le0\)이므로 \(\Delta g(z_1)\le0\)이다. 그런데

$$
\Delta g(z_1)=\Delta u(z_1)+\varepsilon\,\Delta|z|^2=0+4\varepsilon>0
$$

(\(\Delta|z|^2=4\partial\bar\partial(z\bar z)=4\partial z=4\)). contradiction. ∎
:::

:::note 노트의 "why?"
\(z_1\)이 maximum면 \(x\) 방향 한 side수 function \(x\mapsto g(x+iy_1)\)도 \(x_1\)에서 최대다. calculus의 2차 derivative 판정으로 \(g_{xx}(z_1)\le0\)이고, \(y\)도 같다.
:::

:::thm Theorem 11.9
(1) \(u\in h(\mathbb D)\cap C(\bar{\mathbb D})\)이면 \(\mathbb D\)에서 \(u=P[u^*]\)이다. 여기서 \(u^*=u|_{\mathbb T}\).

(2) 추가로 \(u\)가 real이면 \(u=\operatorname{Re}f\)이다. 여기서

$$
f(z)=\int_{-\pi}^{\pi}\frac{e^{it}+z}{e^{it}-z}\,u(e^{it})\,\frac{dt}{2\pi}\in H(\mathbb D).
$$
:::

:::proof
(1) \(v=Hu^*\)라 하자. 즉 \(\mathbb D\)에서 \(v=P[u^*]\)이고 \(v\in h(\mathbb D)\cap C(\bar{\mathbb D})\)이다 (Theorem 11.8). 그러면 \(u-v\in h(\mathbb D)\cap C(\bar{\mathbb D})\)이고 \(\mathbb T\)에서 \(u-v=0\)이다. lemma에 의해 \(\mathbb D\)에서 \(u=v\)이다.

(2) \(u^*\)가 real이므로

$$
P[u^*](z)=\int_{-\pi}^{\pi}\operatorname{Re}\Big[\frac{e^{it}+z}{e^{it}-z}\Big]u^*(t)\,\frac{dt}{2\pi}=\operatorname{Re}f(z).
$$

(1)에 의해 \(\mathbb D\)에서 \(u=P[u^*]\)이므로 \(u=\operatorname{Re}f\)이다. ∎
:::

:::thm Theorem
region 위의 모든 real harmonic function은 **locally** holomorphic function의 real part이다.
:::

:::note
disc마다 잡는 holomorphic function은 서로 다를 수 있다.
:::

:::note Remark
harmonic 성질은 constant multiple, translation 등으로 깨지지 않는다. 따라서 unit disc의 결과를 임의의 center와 radius의 disc에서 쓸 수 있다.
:::
