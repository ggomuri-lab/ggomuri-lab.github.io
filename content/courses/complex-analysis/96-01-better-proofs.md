---
chapter: Review Notes
title: Better Proofs (Chapters 10–11)
---
:::ex Exercise 10.2: no contradiction is needed
Every power series of \(f\) has a zero coefficient. Show that \(f\) is a polynomial.
:::

:::proof Shorter proof
Let \(Z_n=Z(f^{(n)})\). By assumption \(\mathbb C=\bigcup_{n\ge0}Z_n\). A countable union of countable sets is countable, so some \(Z_n\) is uncountable and therefore has a limit point. By the identity theorem \(f^{(n)}\equiv0\). ∎
:::

:::ex Exercise 10.10: read off one coefficient
:::

:::proof Shorter proof
The integral is the coefficient of \(z^3\) in the Taylor series of \(e^z-e^{-z}=2\sinh z\), that is,

$$
\frac{1}{2\pi i}\int_\gamma\frac{e^z-e^{-z}}{z^4}\,dz=\frac{2}{3!}=\frac13 .\quad∎
$$
:::

:::ex Exercise 10.11: expand in a geometric series
:::

:::proof Shorter proof
Let \(|\alpha|<1\). Since \(1-2\alpha\cos\theta+\alpha^2=(1-\alpha e^{i\theta})(1-\alpha e^{-i\theta})\),

$$
\int_0^{2\pi}\frac{d\theta}{1-2\alpha\cos\theta+\alpha^2}=\sum_{m,k\ge0}\alpha^{m+k}\int_0^{2\pi}e^{i(m-k)\theta}\,d\theta=2\pi\sum_{m\ge0}\alpha^{2m}=\frac{2\pi}{1-\alpha^2}.
$$

If \(|\alpha|>1\), take \(\alpha^2\) out of the denominator and apply this to \(1/\alpha\): the value is \(\dfrac{2\pi}{\alpha^2-1}\). ∎
:::

:::ex Exercise 10.12: the Fourier transform of an indicator
:::

:::proof Shorter proof
Let \(g=\chi_{[-1,1]}\). Then \(\displaystyle\int g(s)e^{-ixs}\,ds=\frac{2\sin x}{x}\) and \((g*g)(t)=\max(0,\,2-|t|)\). The transform of \(g*g\) is \(4\sin^2x/x^2\in L^1\), so by the inversion theorem

$$
\int_{-\infty}^{\infty}\frac{4\sin^2x}{x^2}\,e^{itx}\,dx=2\pi\,(g*g)(t),
$$

that is,

$$
\int_{-\infty}^{\infty}\Big(\frac{\sin x}{x}\Big)^2e^{itx}\,dx=\pi\max\Big(0,\,1-\frac{|t|}{2}\Big).\quad∎
$$
:::

:::ex Exercise 10.22: the maximum modulus theorem is enough
:::

:::proof Shorter proof
If \(f\) had no zero in the disc, \(1/f\) would be holomorphic there with \(|1/f|<\frac12\) on the circle. But \(1/f(0)=1\), contrary to the maximum modulus theorem. ∎
:::

:::ex Exercise 11.8: the Schwarz formula without computation
:::

:::proof Shorter proof of the formula
Let \(F(z)\) be \(\dfrac{1}{2\pi}\displaystyle\int_{-\pi}^{\pi}\frac{\zeta+z}{\zeta-z}\,u(\zeta)\,d\theta\), \(\zeta=Re^{i\theta}\). Then \(F\) is holomorphic in \(D(0;R)\), and \(\operatorname{Re}F\) is the Poisson integral of \(u\), so \(\operatorname{Re}F=u\). Hence \(f-F\) is holomorphic with real part \(0\), so it is a constant. Since \(F(0)=u(0)\), the constant is \(i\,v(0)\). ∎
:::

:::ex Exercise 11.9: compare with the Poisson integral
:::

:::proof Another proof, without differentiating
\(u\) is continuous (Step 1 of the solution). Take \(\bar D\subset\Omega\), let \(h\) be harmonic in \(D\) with \(h=u\) on \(\partial D\), and put \(w=u-h\). Then \(w\in C(\bar D)\), \(w=0\) on \(\partial D\), and \(w\) has the area mean value property on small discs in \(D\). If \(M=\max w>0\), the set \(\{w=M\}\) is a nonempty closed subset of \(D\), and by the mean value property it is open. So it equals \(D\), contrary to \(w=0\) on \(\partial D\). Hence \(w\le0\). The same argument for \(-w\) gives \(u=h\). ∎
:::
