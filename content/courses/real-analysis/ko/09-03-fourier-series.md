Fourier series에서

$$
c_n=\frac{1}{2\pi}\int_{-\pi}^{\pi}f(x)\,e^{-inx}\,dx\qquad(n\in\mathbb Z),
$$

일 때 **inversion formula**는 \(f(x)=\sum_{-\infty}^{\infty}c_ne^{inx}\)이다.

:::note 9.4 What is known
\(2\pi\)-periodic \(f\in L^2\)에서 partial sum \(s_n\)은 \(\|s_n-f\|_2\to0\)을 만족한다. 그러나 이것만으로는 모든 점에서 \(s_n(x)\to f(x)\)라고 할 수 없고, \(f\in L^1\)에 유효한 공식도 주지 않는다.
:::

:::thm Absolutely convergent Fourier series
\(f\in L^1(\mathbb T)\)의 Fourier coefficient가 \(c_n\)이고 \(\sum|c_n|<\infty\)라 하자. 그러면 \(f\)의 Fourier series는 a.e.에서 \(f\)로 수렴한다.
:::

:::proof
\(g(x)=\sum_{-\infty}^{\infty}c_ne^{inx}\)라 하자. Weierstrass M-test에 의해 급수는 uniformly converge하므로 \(g\)는 continuous이다. 항별로 적분하면 \(g\)의 Fourier coefficient는

$$
\frac{1}{2\pi}\int_{-\pi}^{\pi}g(x)e^{-ikx}\,dx=\sum_{n}\frac{1}{2\pi}\int_{-\pi}^{\pi}c_ne^{i(n-k)x}\,dx=c_k .
$$

즉 \(f\)와 \(g\)는 Fourier coefficient가 같다. uniqueness theorem에 의해 a.e. \(f=g\)이다. ∎
:::

:::fix 교정
노트는 \(g\)의 Fourier coefficient를 \(\frac{1}{2\pi}c_k\)로 적었는데 \(c_k\)이다. 그래야 \(f=g\) a.e.가 나온다.
:::
