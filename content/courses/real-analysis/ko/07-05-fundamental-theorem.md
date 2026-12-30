\([a,b]\subset\mathbb R\)에서 고전적인 정리는 다음과 같다.

1. \(f\)가 continuous이고 \(F(x)=\int_a^xf(t)\,dt\)이면 \(F'(x)=f(x)\);
2. \(F'\)가 continuous이면 \(F(x)-F(a)=\int_a^xF'(t)\,dt\).

이를 Lebesgue integral로 확장하려 한다. (1) \(f'\)가 continuous라는 가정 대신 \(f'\in L^1\)이면 충분한가? (2) \(f\)가 continuous이고 \([a,b]\)의 거의 모든 점에서 differentiable이면 \(f(x)-f(a)=\int_a^xf'\)가 성립하는가? 둘 다 실패할 수 있다.

:::fix 교정
노트의 (1), (2)는 \(f\)와 \(F\)가 섞여 "\(f(x)-f(a)=\int_a^xF(t)\,dt\)"로 적혀 있다. 위의 두 진술이 맞는 형태이다.
:::

:::ex A derivative which is not integrable
\([0,1]\)에서 \(x\ne0\)이면 \(f(x)=x^2\sin(1/x^2)\), \(f(0)=0\)이라 하자. \(f\)는 모든 점에서 differentiable이지만 \(f'\notin L^1\)이다.
:::

:::proof
\(x>0\)이면

$$
f'(x)=2x\sin\frac{1}{x^2}-\frac2x\cos\frac{1}{x^2},
$$

이므로 \(|f'(x)|\ge\frac2x\big|\cos\frac{1}{x^2}\big|-2x\)이다. \(u=1/x^2\)로 두면

$$
\int_0^1\frac2x\Big|\cos\frac{1}{x^2}\Big|\,dx=\int_1^{\infty}\frac{|\cos u|}{u}\,du=\infty.
$$

따라서 \(\int_0^1|f'|\,dx=\infty\). ∎
:::

:::fix 교정
노트는 \(|f'(x)|\ge-2x+\frac2x\)를 썼는데, \(\cos(1/x^2)=0\)인 점에서 성립하지 않는다. \(|\cos|\)를 남기고 치환해야 한다.
:::

:::ex The Cantor function
Cantor set에서 제거한 각 구간에서 constant인 \([0,1]\)의 Cantor function은 continuous이고 a.e.에서 derivative가 \(0\)이지만 \(f(1)-f(0)=1\ne0=\int_0^1f'\,dm\)이다.
:::

:::def 7.17 Absolute continuity of functions
모든 \(\varepsilon>0\)에 대해 \(\delta>0\)가 있어, 모든 \(n\)과 \(\sum(\beta_i-\alpha_i)<\delta\)인 \(I\) 안의 모든 disjoint segment \((\alpha_1,\beta_1),\dots,(\alpha_n,\beta_n)\)에 대해 다음이 성립하면 \(f:I\to\mathbb C\)는 \(I\)에서 **absolutely continuous** (AC)라 한다.

$$
\sum_{i=1}^{n}|f(\beta_i)-f(\alpha_i)|<\varepsilon .
$$

\(n=1\)에서 AC function은 continuous임을 알 수 있다.
:::

:::thm 7.18
\(I=[a,b]\), \(f:I\to\mathbb R\)가 continuous이고 nondecreasing이라 하자. 다음은 동치이다.

1. (a) \(f\)는 \(I\)에서 AC이다.
2. (b) \(f\)는 measure \(0\)인 set을 measure \(0\)인 set으로 보낸다.
3. (c) \(f\)는 \(I\)에서 a.e. differentiable, \(f'\in L^1\)이고 \(a\le x\le b\)에서 \(f(x)-f(a)=\int_a^xf'(t)\,dt\)이다.
:::

:::fix 교정
노트는 가정을 \(f\in C^1(I)\)로 적었다. 정리의 가정은 continuous이고 nondecreasing이다. \(C^1\)이면 (a)~(c)가 모두 자동이라 정리에 내용이 없어진다.
:::

:::thm 7.20
\(f:I\to\mathbb R\)가 AC이면 \(f\)는 \(I\)에서 a.e. differentiable, \(f'\in L^1(m)\)이고

$$
f(x)-f(a)=\int_a^xf'(t)\,dt\qquad(a\le x\le b).
$$
:::

:::thm 7.21
\(f:[a,b]\to\mathbb R\)가 \([a,b]\)의 **모든** 점에서 differentiable이고 \([a,b]\)에서 \(f'\in L^1\)이면

$$
f(x)-f(a)=\int_a^xf'(t)\,dt\qquad(a\le x\le b).
$$
:::
