---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.4 Integration over Paths
---
:::def Definition 10.8 (line integral)
A continuous function \(\gamma:[\alpha,\beta]\to\mathbb C\) is called a **curve**. \(\gamma^*=\gamma([\alpha,\beta])\) denotes the range of \(\gamma\).

\(\gamma\) is a **path** if \(\gamma\) is piecewise \(C^1\) (continuously differentiable): there are finitely many points \(\alpha=s_0<s_1<\dots<s_n=\beta\) such that for each \(j\) the restriction of \(\gamma\) to \([s_{j-1},s_j]\) has a continuous derivative.

\(\gamma\) is a **closed path** if it is a path with \(\gamma(\alpha)=\gamma(\beta)\).

Given a path \(\gamma:[\alpha,\beta]\to\mathbb C\) and \(f\in C(\gamma^*)\),

$$
\int_\gamma f(z)\,dz=\int_\alpha^\beta f(\gamma(t))\,\gamma'(t)\,dt
$$

is the **line integral** of \(f\) over \(\gamma\).
:::

## Basic properties

:::thm (1) Independence of parametrization
Let \(\phi:[a,b]\to[\alpha,\beta]\) be one-to-one and onto with \(\phi(a)=\alpha\), \(\phi(b)=\beta\) (and continuously differentiable). Then

$$
\int_{\gamma\circ\phi}f(z)\,dz=\int_\gamma f(z)\,dz .
$$
:::

:::proof

$$
\begin{aligned}
\int_{\gamma\circ\phi}f(z)\,dz&=\int_a^b f(\gamma\circ\phi(t))\,(\gamma\circ\phi(t))'\,dt\\
&=\int_a^b f(\gamma(\phi(t)))\,\gamma'(\phi(t))\,\phi'(t)\,dt\qquad(\text{chain rule})\\
&=\int_\alpha^\beta f(\gamma(k))\,\gamma'(k)\,dk=\int_\gamma f(z)\,dz\qquad(\phi(t)=k,\ \phi'(t)\,dt=dk).\quad∎
\end{aligned}
$$

So the reparametrization has not changed the integral.
:::

:::thm (2) Opposite path
For a path \(\gamma:[\alpha,\beta]\to\mathbb C\) define \(-\gamma:[-\beta,-\alpha]\to\mathbb C\) by \((-\gamma)(t)=\gamma(-t)\). Then \(\gamma^*=(-\gamma)^*\), but

$$
\int_{-\gamma}f(z)\,dz=-\int_\gamma f(z)\,dz .
$$
:::

:::proof

$$
\int_{-\gamma}f(z)\,dz=\int_{-\beta}^{-\alpha}f(\gamma(-t))\,(-1)\,\gamma'(-t)\,dt
\overset{-t=k}{=}\int_\beta^\alpha f(\gamma(k))\,\gamma'(k)\,dk
=-\int_\alpha^\beta f(\gamma(k))\,\gamma'(k)\,dk=-\int_\gamma f(z)\,dz.\quad∎
$$
:::

:::fix 교정
노트의 마지막 줄은 \(=\int_\gamma f\,dz\)로 적혀 마이너스 sign이 빠졌다.
:::

:::thm (3) Estimate

$$
\left|\int_\gamma f(z)\,dz\right|\le\|f\|_{\gamma^*}\int_\alpha^\beta|\gamma'(t)|\,dt=\|f\|_{\gamma^*}\,\ell(\gamma),
$$

where \(\|f\|_{\gamma^*}=\sup_{\gamma^*}|f|\) and \(\ell(\gamma)\) is the length of the path \(\gamma\).
:::

## 10.9 Special cases

:::ex (a) Positively oriented circle
If \(a\in\mathbb C\) and \(r>0\), the path \(\gamma(t)=a+re^{it}\ (0\le t\le2\pi)\) is the positively oriented circle with center \(a\) and radius \(r\). We have

$$
\int_\gamma f(z)\,dz=ri\int_0^{2\pi}f(a+re^{it})\,e^{it}\,dt,\qquad \ell(\gamma)=2\pi r .
$$
:::

:::ex (b) Oriented interval
For \(a,b\in\mathbb C\), the path \(\gamma(t)=a+(b-a)t\ (0\le t\le1)\) is the oriented interval \([a,b]\); \(\ell(\gamma)=|b-a|\) and

$$
\int_{[a,b]}f(z)\,dz=(b-a)\int_0^1f(a+(b-a)t)\,dt .
$$

If

$$
\gamma_1(t)=\frac{a(\beta-t)+b(t-\alpha)}{\beta-\alpha}\qquad(\alpha\le t\le\beta),
$$

we obtain an equivalent path, which we still denote by \([a,b]\). The path opposite to \([a,b]\) is \([b,a]\).
:::

:::fix 교정
노트의 \(\ell(\gamma)=b-a\)는 \(|b-a|\)이고, \(\gamma_1\)의 numerator \(a(\beta-1)\)은 \(a(\beta-t)\)이다. 그래야 \(\gamma_1(\alpha)=a\), \(\gamma_1(\beta)=b\)가 된다.
:::

:::ex (c) Triangle
Let \(\{a,b,c\}\subset\mathbb C\) (ordered) and let \(\Delta=\Delta(a,b,c)\) be the triangle with vertices \(a,b,c\) (the smallest convex set containing \(a,b,c\)). Define

$$
\int_{\partial\Delta}f:=\int_{[a,b]}f+\int_{[b,c]}f+\int_{[c,a]}f .
$$
:::
