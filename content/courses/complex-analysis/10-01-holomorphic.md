---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.1 Complex Differentiation and Holomorphic Functions
---
## Notation

\(\Omega\) is an open set in \(\mathbb C\). We call \(\Omega\) a **region** if it is open and connected, i.e. it cannot be split into two nonempty sets \(A, B\) with \(\bar A\cap B=\emptyset=A\cap\bar B\).

:::def Definition 10.2 (complex derivative)
Let \(f: \Omega\to\mathbb C\) be a complex function and \(z_0\in\Omega\). If the limit exists,

$$
f'(z_0)=\lim_{z\to z_0}\frac{f(z)-f(z_0)}{z-z_0}
$$

is the **derivative of \(f\) at \(z_0\)**.

That is, \(f'(z_0)\) exists if to every \(\varepsilon>0\) there is \(\delta>0\) such that for all \(z\in D'(z_0;\delta)\),

$$
\left|\frac{f(z)-f(z_0)}{z-z_0}-f'(z_0)\right|<\varepsilon .
$$

\(f\) is **holomorphic** on (in) \(\Omega\) if \(f'(z_0)\) exists for every \(z_0\in\Omega\). We write \(f\in H(\Omega)\).
:::

## Basic properties

(1) If \(f,g\in H(\Omega)\), then \(f+g,\ fg,\ f/g\in H(\Omega)\), where for \(f/g\) we need \(g\) zero-free (\(g(z)\ne0\) for all \(z\in\Omega\)). Moreover,

$$
(fg)'=f'g+fg',\qquad (f\pm g)'=f'\pm g',\qquad \Big(\frac fg\Big)'=\frac{f'g-fg'}{g^2}.
$$

:::fix 교정
노트에는 몫의 derivative가 \((f'g+fg')/g^2\)로 적혀 있다. numerator의 sign은 \(-\)이다.
:::

If \(f\in H(\Omega)\), \(f(\Omega)\subset\Omega_1\), \(g\in H(\Omega_1)\) and \(h=g\circ f\), then \(h\in H(\Omega)\): from \(f: \Omega\to\mathbb C\) and \(g: \Omega_1(\supseteq f(\Omega))\to\mathbb C\) we get a holomorphic \(h: \Omega\to\mathbb C\).

:::thm (2) Chain rule
Let \(h=g\circ f\in H(\Omega)\). Then \(h'(z_0)=g'(f(z_0))\,f'(z_0)\) for \(z_0\in\Omega\).
:::

:::proof
Fix \(z_0\in\Omega\) and put \(w_0=f(z_0)\). Then

$$
f(z)-f(z_0)=\big[f'(z_0)+\varepsilon(z)\big](z-z_0),\qquad
g(w)-g(w_0)=\big[g'(w_0)+\eta(w)\big](w-w_0),
$$

where \(\varepsilon(z)\to0\) as \(z\to z_0\) and \(\eta(w)\to0\) as \(w\to w_0\). Put \(w=f(z)\). For \(z\ne z_0\),

$$
\begin{aligned}
\frac{h(z)-h(z_0)}{z-z_0}&=\frac{g(f(z))-g(f(z_0))}{z-z_0}
=\frac{\big[g'(f(z_0))+\eta(f(z))\big]\,\big(f'(z_0)+\varepsilon(z)\big)(z-z_0)}{z-z_0}\\
&=\big(g'(f(z_0))+\eta(f(z))\big)\big(f'(z_0)+\varepsilon(z)\big).
\end{aligned}
$$

Letting \(z\to z_0\),

$$
\lim_{z\to z_0}\frac{h(z)-h(z_0)}{z-z_0}=g'(f(z_0))\,f'(z_0),
$$

since \(f\) is continuous at \(z_0\) (\(\because f\in H(\Omega)\)). ∎
:::

:::ex Examples 10.4
(1) Every polynomial is holomorphic on \(\mathbb C\).

(2) \(\dfrac1z\in H(\mathbb C\setminus\{0\})\).

(3) \(e^z\in H(\mathbb C)\).
:::

:::def Definition (entire function)
\(f\) is **entire** if \(f\) is holomorphic in the whole plane.
:::
