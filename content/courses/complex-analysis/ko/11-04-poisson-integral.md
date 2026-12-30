:::def Definition (Poisson integral)
\(\mathbb T=\{z\in\mathbb C:|z|=1\}\) (unit circle), \(f\in L^1(\mathbb T)\) (\(\mathbb R\) 위의 \(2\pi\)-periodic function으로 한 주기에서 integrable)라 하자. \(f\)의 **Poisson integral**은

$$
P[f](re^{i\theta})=\int_{-\pi}^{\pi}P_r(\theta-t)\,f(t)\,\frac{dt}{2\pi}.
$$
:::

:::fix 교정
노트의 "\(f\in L^1(\mathbb R)\), \(2\pi\)-periodic"은 그대로는 \(0\)function만 가능하다. 한 주기 위에서 integral 가능하다는 뜻이다.
:::

:::thm Theorem 11.7
\(f\in L^1(\mathbb T)\)이면 \(P[f]\in h(\mathbb D)\) (**harmonic**)이다.
:::

:::proof
WLOG \(f\)는 real (\(f=u+iv\in h(\mathbb D)\iff u,v\in h(\mathbb D)\)). 그러면

$$
P[f](z)=\int_{-\pi}^{\pi}\operatorname{Re}\Big[\frac{e^{it}+z}{e^{it}-z}\Big]f(t)\,\frac{dt}{2\pi}=\operatorname{Re}\Big[\int_{-\pi}^{\pi}\frac{e^{it}+z}{e^{it}-z}f(t)\,\frac{dt}{2\pi}\Big]
$$

$$
=\operatorname{Re}\Big[\int_{-\pi}^{\pi}\frac{e^{it}f(t)}{e^{it}-z}\,\frac{dt}{2\pi}\Big]+\operatorname{Re}\Big[z\int_{-\pi}^{\pi}\frac{f(t)}{e^{it}-z}\,\frac{dt}{2\pi}\Big].
$$

\(e^{it}f(t)\,dt/2\pi\)와 \(f(t)\,dt/2\pi\)는 complex measure이므로 두 integral은 모두 power series로 표현되고, 따라서 \(\mathbb D\)에서 holomorphic이다. 그러므로 \(P[f]\)는 holomorphic function의 real part이며 harmonic이다. ∎
:::

:::fix 교정
노트는 마지막에 \(P[f]\in H(\mathbb D)\)를 거쳐 \(h(\mathbb D)\)라고 적었다. \(P[f]\)는 holomorphic function의 **real part**라서 harmonic이지만, 일반적으로 holomorphic은 아니다.
:::

:::thm Theorem 11.8
\(f\in C(\mathbb T)\)에 대해 다음을 정의한다.

$$
Hf=\begin{cases}f, & z\in\mathbb T,\\ P[f], & z\in\mathbb D.\end{cases}
$$

그러면 \(Hf\in h(\mathbb D)\cap C(\bar{\mathbb D})\)이다.
:::

:::proof case 1: \(f\)가 trigonometric polynomial
\(f(t)=\sum_{n=-N}^{N}c_ne^{int}\)라 하자. \(\{e^{int}\}\)가 orthogonal이므로

$$
P[f](re^{i\theta})=\int_{-\pi}^{\pi}\Big(\sum_{n=-\infty}^{\infty}r^{|n|}e^{in(\theta-t)}\Big)\Big(\sum_{m=-N}^{N}c_me^{imt}\Big)\frac{dt}{2\pi}=\sum_{n=-N}^{N}r^{|n|}c_ne^{in\theta}.
$$

이는 \(z^n\)과 \(\bar z^{\,n}\)의 결합이므로 \(\mathbb D\)에서 harmonic, \(\bar{\mathbb D}\)에서 continuous이고 \(\mathbb T\)에서 \(f\)와 같다.
:::

:::proof case 2: \(f\in C(\mathbb T)\)
\(\|g_k-f\|_{L^\infty(\mathbb T)}\to0\)인 trigonometric polynomial \(g_1,g_2,\dots\)를 택한다 (uniformly dense: Sec. 4.24, trigonometric system의 completeness, 또는 Stone–Weierstrass).

모든 \(g\in C(\mathbb T)\)에 대해 \(P_r>0\)이고 \(\int P_r\,dt/2\pi=1\)이므로

$$
|P[g](re^{i\theta})|=\Big|\int_{-\pi}^{\pi}P_r(\theta-t)g(t)\,\frac{dt}{2\pi}\Big|\le\|g\|_{L^\infty(\mathbb T)}\cdot1 .
$$

따라서 모든 \(r\in[0,1)\), \(\theta\)에 대해

$$
|P[g_k]-P[f]|=|P[g_k-f]|\le\|g_k-f\|_{L^\infty(\mathbb T)}\to0,
$$

이고 \(\mathbb T\)에서는 \(Hg_k-Hf=g_k-f\)이다. 그러므로 \(\|Hg_k-Hf\|_{L^\infty(\bar{\mathbb D})}\to0\), 즉 \(\bar{\mathbb D}\)에서 \(Hg_k\rightrightarrows Hf\)이다. 따라서 \(Hf\in C(\bar{\mathbb D})\)이고, \(\mathbb D\)에서의 harmonicity는 Theorem 11.7이다. ∎
:::

:::fix 교정
case 1에서 노트는 \(\sum r^{|n|}c_ne^{in\theta}\in H(\mathbb D)\)라고 적었다. 음수 \(n\)의 항은 \(\bar z^{|n|}\)이므로 holomorphic이 아니라 harmonic이다. 또 case 2의 inequality는 "\(P_r\)가 decreasing function"가 아니라 \(P_r>0\)과 integral값 \(1\)에서 나온다.
:::
