:::thm Theorem (mean value property)
\(f\in H(\bar D(a;r))\) (closed disc를 포함하는 open set에서 holo)라 하자. 그러면

$$
f(a)=\frac{1}{2\pi}\int_0^{2\pi}f(a+re^{i\theta})\,d\theta .
$$
:::

:::proof
\(\gamma(t)=a+re^{it}\)에 대한 CIF에 의해

$$
f(a)=\frac{1}{2\pi i}\oint_{|\zeta-a|=r}\frac{f(\zeta)}{\zeta-a}\,d\zeta=\frac{1}{2\pi}\int_0^{2\pi}f(a+re^{i\theta})\,d\theta .\quad∎
$$
:::

:::thm Theorem 10.22 (Parseval's identity)
\(f\in H(\bar D(a;r))\)이면

$$
\sum_{n=0}^{\infty}\left|\frac{f^{(n)}(a)}{n!}\right|^2r^{2n}=\frac{1}{2\pi}\int_0^{2\pi}|f(a+re^{i\theta})|^2\,d\theta .
$$
:::

:::proof
\(|z-a|\le r\)에서 \(f(z)=\sum_{n=0}^{\infty}\dfrac{f^{(n)}(a)}{n!}(z-a)^n\)이므로

$$
f(a+re^{i\theta})=\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}r^n\,e^{in\theta}.
$$

\(\{e^{in\theta}\}_{n\in\mathbb Z}\)는 \(L^2\)의 orthonormal basis이다. \(e^{-in\theta}\)를 곱하면

$$
f(a+re^{i\theta})e^{-in\theta}=\sum_{k=0}^{\infty}\frac{f^{(k)}(a)}{k!}r^k e^{i(k-n)\theta},
$$

그리고 \(\int_0^{2\pi}e^{i(k-n)\theta}d\theta\)는 \(k=n\)이면 \(2\pi\), \(k\ne n\)이면 \(0\)이므로

$$
\frac{f^{(n)}(a)}{n!}r^n=\frac{1}{2\pi}\int_0^{2\pi}f(a+re^{i\theta})\,e^{-in\theta}\,d\theta .\tag{*}
$$

이제 \(|f|^2=f\cdot\bar f\)로 쓰고 \(f\)를 전개한다 (series는 circle 위에서 uniformly converge).

$$
\frac{1}{2\pi}\int_0^{2\pi}|f(a+re^{i\theta})|^2d\theta
=\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}r^n\cdot\frac{1}{2\pi}\int_0^{2\pi}\overline{f(a+re^{i\theta})}\,e^{in\theta}\,d\theta .
$$

\(\overline{f(a+re^{i\theta})e^{-in\theta}}=\overline{f(a+re^{i\theta})}\,e^{in\theta}\)이므로 \((*)\)에 의해 마지막 integral은 \(\overline{f^{(n)}(a)r^n/n!}\)이다. 따라서

$$
\frac{1}{2\pi}\int_0^{2\pi}|f|^2d\theta=\sum_{n=0}^{\infty}\left|\frac{f^{(n)}(a)}{n!}\right|^2r^{2n}.\quad∎
$$
:::

:::fix 교정
노트는 이 단계를 \(f(z)^2=f(z)\cdot f(z)\)로 적었다. 필요한 것은 \(f^2\)가 아니라 \(|f|^2=f\bar f\)이다.
:::
