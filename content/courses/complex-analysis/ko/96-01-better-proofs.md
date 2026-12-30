:::ex Exercise 10.2: 귀류법이 필요 없다
\(f\)의 모든 power series에 \(0\)인 계수가 있으면 \(f\)는 polynomial임을 보여라.
:::

:::proof Shorter proof
\(Z_n=Z(f^{(n)})\)이라 하자. 가정에 의해 \(\mathbb C=\bigcup_{n\ge0}Z_n\)이다. countable set의 countable union은 countable이므로 어떤 \(Z_n\)은 uncountable이고, 따라서 limit point를 갖는다. identity theorem에 의해 \(f^{(n)}\equiv0\)이다. ∎
:::

:::ex Exercise 10.10: 계수 하나만 읽으면 된다
:::

:::proof Shorter proof
이 적분은 \(e^z-e^{-z}=2\sinh z\)의 Taylor series에서 \(z^3\)의 계수이다. 즉

$$
\frac{1}{2\pi i}\int_\gamma\frac{e^z-e^{-z}}{z^4}\,dz=\frac{2}{3!}=\frac13 .\quad∎
$$
:::

:::ex Exercise 10.11: geometric series로 전개
:::

:::proof Shorter proof
\(|\alpha|<1\)이라 하자. \(1-2\alpha\cos\theta+\alpha^2=(1-\alpha e^{i\theta})(1-\alpha e^{-i\theta})\)이므로

$$
\int_0^{2\pi}\frac{d\theta}{1-2\alpha\cos\theta+\alpha^2}=\sum_{m,k\ge0}\alpha^{m+k}\int_0^{2\pi}e^{i(m-k)\theta}\,d\theta=2\pi\sum_{m\ge0}\alpha^{2m}=\frac{2\pi}{1-\alpha^2}.
$$

\(|\alpha|>1\)이면 분모에서 \(\alpha^2\)을 묶어 내고 \(1/\alpha\)에 적용한다. 값은 \(\dfrac{2\pi}{\alpha^2-1}\)이다. ∎
:::

:::ex Exercise 10.12: indicator의 Fourier transform
:::

:::proof Shorter proof
\(g=\chi_{[-1,1]}\)이라 하자. 그러면 \(\displaystyle\int g(s)e^{-ixs}\,ds=\frac{2\sin x}{x}\)이고 \((g*g)(t)=\max(0,\,2-|t|)\)이다. \(g*g\)의 transform은 \(4\sin^2x/x^2\in L^1\)이므로 inversion theorem에 의해

$$
\int_{-\infty}^{\infty}\frac{4\sin^2x}{x^2}\,e^{itx}\,dx=2\pi\,(g*g)(t),
$$

즉

$$
\int_{-\infty}^{\infty}\Big(\frac{\sin x}{x}\Big)^2e^{itx}\,dx=\pi\max\Big(0,\,1-\frac{|t|}{2}\Big).\quad∎
$$
:::

:::ex Exercise 10.22: maximum modulus theorem만으로 충분하다
:::

:::proof Shorter proof
\(f\)가 disc에서 zero가 없으면 \(1/f\)는 거기서 holomorphic이고 원 위에서 \(|1/f|<\frac12\)이다. 그런데 \(1/f(0)=1\)이므로 maximum modulus theorem에 모순이다. ∎
:::

:::ex Exercise 11.8: 계산 없는 Schwarz formula
:::

:::proof Shorter proof of the formula
\(\zeta=Re^{i\theta}\)에 대해 \(F(z)=\dfrac{1}{2\pi}\displaystyle\int_{-\pi}^{\pi}\frac{\zeta+z}{\zeta-z}\,u(\zeta)\,d\theta\)라 하자. \(F\)는 \(D(0;R)\)에서 holomorphic이고 \(\operatorname{Re}F\)는 \(u\)의 Poisson integral이므로 \(\operatorname{Re}F=u\)이다. 따라서 \(f-F\)는 real part가 \(0\)인 holomorphic function이므로 상수이다. \(F(0)=u(0)\)이므로 그 상수는 \(i\,v(0)\)이다. ∎
:::

:::ex Exercise 11.9: Poisson integral과 비교
:::

:::proof Another proof, without differentiating
\(u\)는 continuous이다(풀이의 Step 1). \(\bar D\subset\Omega\)를 잡고, \(\partial D\)에서 \(h=u\)인 \(D\)의 harmonic function \(h\)를 택해 \(w=u-h\)로 두자. 그러면 \(w\in C(\bar D)\), \(\partial D\)에서 \(w=0\)이고, \(w\)는 \(D\) 안의 작은 disc에서 area mean value property를 갖는다. \(M=\max w>0\)이면 \(\{w=M\}\)은 \(D\)의 nonempty closed subset이고, mean value property에 의해 open이다. 따라서 \(D\)와 같아져 \(\partial D\)에서 \(w=0\)에 모순이다. 그러므로 \(w\le0\)이다. \(-w\)에 같은 논법을 쓰면 \(u=h\)이다. ∎
:::
