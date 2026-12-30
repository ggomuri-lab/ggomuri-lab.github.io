:::thm 7.11
\(f\in L^1(\mathbb R)\), \(F(x)=\int_{-\infty}^{x}f\,dm\)이면 a.e. \([m]\)로 \(F'(x)=f(x)\)이다.
:::

:::proof
\(x\)를 \(f\)의 Lebesgue point, \(\delta_i>0\), \(\delta_i\to0\), \(E_i=[x,x+\delta_i]\subset B(x,2\delta_i)\)라 하자. \(\{E_i\}\)는 \(x\)로 nicely shrink하므로 Theorem 7.10에 의해

$$
f(x)=\lim_{i\to\infty}\frac{1}{m(E_i)}\int_x^{x+\delta_i}f\,dm=\lim_{i\to\infty}\frac{F(x+\delta_i)-F(x)}{\delta_i}.
$$

즉 \(x\)에서 \(F\)의 right-hand derivative는 \(f(x)\)이다. \(E_i=[x-\delta_i,x]\)로 두면 left-hand derivative도 \(f(x)\)이다. ∎
:::

:::thm 7.13
각 \(x\in\mathbb R^k\)에 대해 \(\{E_i(x)\}\)가 \(x\)로 nicely shrink하고, \(\mu\)가 \(\mu\perp m\)인 complex Borel measure라 하자. 그러면

$$
\lim_{i\to\infty}\frac{\mu(E_i(x))}{m(E_i(x))}=0\qquad\text{a.e. }[m].
$$
:::

:::thm 7.14
각 \(x\)에서 \(\{E_i(x)\}\)가 \(x\)로 nicely shrink하고, \(d\mu=f\,dm+d\mu_s\)를 complex Borel measure \(\mu\)의 \(m\)에 대한 Lebesgue decomposition이라 하자. 그러면

$$
\lim_{i\to\infty}\frac{\mu(E_i(x))}{m(E_i(x))}=f(x)\qquad\text{a.e. }[m].
$$

특히 \(\mu\perp m\)일 필요충분조건은 a.e. \([m]\)로 \((D\mu)(x)=0\)인 것이다.
:::

:::proof
\(\mu_s\perp m\)이므로 Theorem 7.13과 7.10에 의해 a.e. \([m]\)로

$$
\lim_{i\to\infty}\frac{\mu(E_i(x))}{m(E_i(x))}=\lim_{i\to\infty}\frac{1}{m(E_i(x))}\Big(\int_{E_i(x)}f\,dm+\mu_s(E_i(x))\Big)=f(x).\quad∎
$$
:::
