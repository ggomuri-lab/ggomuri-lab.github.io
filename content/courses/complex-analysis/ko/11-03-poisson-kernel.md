\(\mathbb D\)를 open unit disc, \(f\in H(\bar{\mathbb D})\) (closed disc의 neighborhood에서 holo)라 하자. CIF에 의해 모든 \(z\in\mathbb D\)에서

$$
f(z)=\frac{1}{2\pi i}\oint_{|\zeta|=1}\frac{f(\zeta)}{\zeta-z}\,d\zeta
=\frac{1}{2\pi i}\int_{-\pi}^{\pi}\frac{f(e^{i\theta})}{e^{i\theta}-z}\,ie^{i\theta}\,d\theta
=\frac{1}{2\pi}\int_{-\pi}^{\pi}\frac{f(e^{i\theta})}{1-ze^{-i\theta}}\,d\theta .
$$

\(\dfrac{1}{1-ze^{-i\theta}}\)를 **Cauchy kernel**이라 한다.

:::proof Poisson 핵의 유도
\(z\in\mathbb D\)를 고정하고 다음을 생각하자.

$$
g(w)=f(w)\,\frac{1-|z|^2}{1-\bar z w}\in H(\bar{\mathbb D})\qquad(1-\bar zw\ne0\ \ \forall w\in\bar{\mathbb D}).
$$

위의 formula에 의해

$$
g(z)=\frac{1}{2\pi}\int_{-\pi}^{\pi}\frac{g(e^{i\theta})}{1-ze^{-i\theta}}\,d\theta,
$$

이고 \(g(z)=f(z)\)이다. 또한 \(\overline{1-ze^{-i\theta}}=1-\bar ze^{i\theta}\)이므로

$$
\frac{g(e^{i\theta})}{1-ze^{-i\theta}}=\frac{f(e^{i\theta})(1-|z|^2)}{(1-ze^{-i\theta})(1-\bar ze^{i\theta})}=f(e^{i\theta})\,\frac{1-|z|^2}{|1-ze^{-i\theta}|^2}.
$$

따라서 모든 \(z\in\mathbb D\)에서 (**Poisson integral formula**)

$$
f(z)=\int_{-\pi}^{\pi}f(e^{i\theta})\,\frac{1-|z|^2}{|1-ze^{-i\theta}|^2}\,\frac{d\theta}{2\pi}.
$$
:::

:::def Notation (Poisson kernel)

$$
P(z,e^{i\theta})=\frac{1-|z|^2}{|1-ze^{-i\theta}|^2}.
$$
:::

:::thm Theorem
\(f\in H(\mathbb D)\cap C(\bar{\mathbb D})\)이면 모든 \(z\in\mathbb D\)에서

$$
f(z)=\int_{-\pi}^{\pi}f(e^{i\theta})\,P(z,e^{i\theta})\,\frac{d\theta}{2\pi}.
$$
:::

:::proof
\(0<r<1\)에 대해 \(f_r(z)=f(rz)\)라 하자. 그러면 \(f_r\in H(\bar{\mathbb D})\)이므로 Poisson integral formula에 의해

$$
f(rz)=\int_{-\pi}^{\pi}f(re^{i\theta})\,P(z,e^{i\theta})\,\frac{d\theta}{2\pi}.
$$

\(r\uparrow1\)이면 continuity에 의해 \(f(rz)\to f(z)\)이다. integrand는 \(\sup_{\bar{\mathbb D}}|f|\cdot P(z,e^{i\theta})\)로 dominate되며 이는 integrable이다 (\(\because\) \(f\)는 compact set \(\bar{\mathbb D}\)에서 continuous). LDCT에 의해

$$
\lim_{r\uparrow1}\int_{-\pi}^{\pi}f(re^{i\theta})P\,\frac{d\theta}{2\pi}=\int_{-\pi}^{\pi}f(e^{i\theta})P\,\frac{d\theta}{2\pi}.\quad∎
$$
:::

:::fix 교정
노트의 dominating function은 \(\sup_{|z|=r}|f|\)로 적혀 있다. LDCT에는 \(r\)와 무관한 dominating function이 필요하므로 \(\sup_{\bar{\mathbb D}}|f|\)를 쓴다.
:::

:::thm Properties of the Poisson kernel
(1) \(P(z,e^{it})=\dfrac{1-|z|^2}{|e^{it}-z|^2}=\operatorname{Re}\Big[\dfrac{e^{it}+z}{e^{it}-z}\Big]\). \(z=re^{i\theta}\)로 쓰면

$$
P(re^{i\theta},e^{it})=\frac{1-r^2}{1-2r\cos(\theta-t)+r^2}=P_r(\theta-t),\qquad P_r(\theta)=\frac{1-r^2}{1-2r\cos\theta+r^2}.
$$

(2) \(0\le r<1,\ t\in\mathbb R\)에 대해

$$
P_r(t)=\sum_{n=-\infty}^{\infty}r^{|n|}e^{int}=1+2\sum_{n=1}^{\infty}r^n\cos nt .
$$

(3) \(\displaystyle\int_{-\pi}^{\pi}P_r(t)\,\frac{dt}{2\pi}=1\).

(4) \(P_r(t)=P_r(-t)\) (\(\cos\)은 even)이고, \(r\in[0,1)\)에서 \(P_r(t)>0\)이다.

(5) 고정한 \(r\in[0,1)\)에 대해 \(P_r(t)\)는 \([0,\pi]\)에서 \(t\)의 decreasing function이다 (\(\cos t\)가 감소하므로 denominator가 커진다).

(6) 모든 \(t\in(0,\pi]\)에서 \(\lim_{r\to1}P_r(t)=0\).
:::

:::proof (3)

$$
\int_{-\pi}^{\pi}P_r(t)\,\frac{dt}{2\pi}=1+2\sum_{n=1}^{\infty}r^n\int_{-\pi}^{\pi}\cos nt\,\frac{dt}{2\pi}=1+2\sum_{n=1}^{\infty}r^n\Big[\frac{\sin nt}{n}\Big]_{-\pi}^{\pi}\frac{1}{2\pi}=1 .
$$

\(\big|\sum r^n\cos nt\big|\le\sum r^n=\dfrac{r}{1-r}<\infty\) (geometric series)이므로 LDCT에 의해 term-by-term integration가 정당하다. ∎
:::

:::fix 교정
(6)은 노트에 \(t\in[0,\pi]\)로 적혀 있다. \(t=0\)에서는 \(P_r(0)=\dfrac{1+r}{1-r}\to\infty\)이므로 \(t\ne0\)이어야 한다.
:::

:::note 그래프로 보면
\(P_r(0)=\dfrac{1+r}{1-r}\), \(P_r(\pi)=\dfrac{1-r}{1+r}\). \(r\to1\)로 갈수록 분포가 \(0\) 주위로 몰린다. 하지만 area(\(dt/2\pi\) integral)는 \(1\)로 같다.
:::

:::note Remark: convolution

$$
f(re^{i\theta})=\int_{-\pi}^{\pi}f(e^{it})\,P_r(\theta-t)\,\frac{dt}{2\pi}
$$

는 **convolution**이다 (group 위에 measure가 정의되면 convolution을 할 수 있다).
:::
