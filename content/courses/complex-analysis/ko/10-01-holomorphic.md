## Notation

\(\Omega\)는 \(\mathbb C\)의 open set이다. \(\Omega\)가 open이고 connected, 즉 \(\bar A\cap B=\emptyset=A\cap\bar B\)인 empty set이 아닌 두 set \(A, B\)로 나눌 수 없으면 \(\Omega\)를 **region**이라 한다.

:::def Definition 10.2 (complex derivative)
\(f: \Omega\to\mathbb C\)를 complex function, \(z_0\in\Omega\)라 하자. 다음 limit이 존재하면

$$
f'(z_0)=\lim_{z\to z_0}\frac{f(z)-f(z_0)}{z-z_0}
$$

이를 **\(z_0\)에서 \(f\)의 derivative**라 한다.

즉 모든 \(\varepsilon>0\)에 대해 \(\delta>0\)가 있어 모든 \(z\in D'(z_0;\delta)\)에서 다음이 성립하면 \(f'(z_0)\)가 존재한다.

$$
\left|\frac{f(z)-f(z_0)}{z-z_0}-f'(z_0)\right|<\varepsilon .
$$

모든 \(z_0\in\Omega\)에서 \(f'(z_0)\)가 존재하면 \(f\)는 \(\Omega\)에서 **holomorphic**이라 하고 \(f\in H(\Omega)\)로 쓴다.
:::

## 기본 성질

(1) \(f,g\in H(\Omega)\)이면 \(f+g,\ fg,\ f/g\in H(\Omega)\)이다. 단 \(f/g\)에서는 \(g\)가 zero-free (모든 \(z\in\Omega\)에서 \(g(z)\ne0\))이어야 한다. 또한

$$
(fg)'=f'g+fg',\qquad (f\pm g)'=f'\pm g',\qquad \Big(\frac fg\Big)'=\frac{f'g-fg'}{g^2}.
$$

:::fix 교정
노트에는 몫의 derivative가 \((f'g+fg')/g^2\)로 적혀 있다. numerator의 sign은 \(-\)이다.
:::

\(f\in H(\Omega)\), \(f(\Omega)\subset\Omega_1\), \(g\in H(\Omega_1)\), \(h=g\circ f\)이면 \(h\in H(\Omega)\)이다. \(f: \Omega\to\mathbb C\)와 \(g: \Omega_1(\supseteq f(\Omega))\to\mathbb C\)로부터 holomorphic \(h: \Omega\to\mathbb C\)를 얻는다.

:::thm (2) Chain rule
\(h=g\circ f\in H(\Omega)\)라 하자. \(z_0\in\Omega\)에서 \(h'(z_0)=g'(f(z_0))\,f'(z_0)\)이다.
:::

:::proof
\(z_0\in\Omega\)를 고정하고 \(w_0=f(z_0)\)라 두자. 그러면

$$
f(z)-f(z_0)=\big[f'(z_0)+\varepsilon(z)\big](z-z_0),\qquad
g(w)-g(w_0)=\big[g'(w_0)+\eta(w)\big](w-w_0),
$$

여기서 \(z\to z_0\)일 때 \(\varepsilon(z)\to0\), \(w\to w_0\)일 때 \(\eta(w)\to0\)이다. \(w=f(z)\)라 두면 \(z\ne z_0\)에 대해

$$
\begin{aligned}
\frac{h(z)-h(z_0)}{z-z_0}&=\frac{g(f(z))-g(f(z_0))}{z-z_0}
=\frac{\big[g'(f(z_0))+\eta(f(z))\big]\,\big(f'(z_0)+\varepsilon(z)\big)(z-z_0)}{z-z_0}\\
&=\big(g'(f(z_0))+\eta(f(z))\big)\big(f'(z_0)+\varepsilon(z)\big).
\end{aligned}
$$

\(z\to z_0\)로 보내면

$$
\lim_{z\to z_0}\frac{h(z)-h(z_0)}{z-z_0}=g'(f(z_0))\,f'(z_0),
$$

이는 \(f\)가 \(z_0\)에서 continuous이기 때문이다 (\(\because f\in H(\Omega)\)). ∎
:::

:::ex Examples 10.4
(1) 모든 polynomial은 \(\mathbb C\)에서 holomorphic이다.

(2) \(\dfrac1z\in H(\mathbb C\setminus\{0\})\).

(3) \(e^z\in H(\mathbb C)\).
:::

:::def Definition (entire function)
\(f\)가 평면 전체에서 holomorphic이면 \(f\)를 **entire**라 한다.
:::
