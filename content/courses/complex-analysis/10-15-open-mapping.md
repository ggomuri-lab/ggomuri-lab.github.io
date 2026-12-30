---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.15 The Open Mapping Theorem
---
If \(\Omega\) is a region and \(f\in H(\Omega)\), then \(f(\Omega)\) is either a region or a point.

:::thm Lemma 10.29
If \(f\in H(\Omega)\) and \(g\) is defined on \(\Omega\times\Omega\) by

$$
g(z,w)=\begin{cases}\dfrac{f(z)-f(w)}{z-w}, & w\ne z,\\[4pt] f'(z), & w=z,\end{cases}
$$

then \(g\) is continuous on \(\Omega\times\Omega\).
:::

:::proof
Fix \(a\in\Omega\) and \(\varepsilon>0\). There is \(r>0\) with \(D(a;r)\subset\Omega\) and \(|f'(\zeta)-f'(a)|<\varepsilon\) for all \(\zeta\in D(a;r)\). If \(z,w\in D(a;r)\) and \(\zeta(t)=(1-t)z+tw\), then \(\zeta(t)\in D(a;r)\) for \(0\le t\le1\) (convexity), and for \(z\ne w\), by the FTC,

$$
g(z,w)-g(a,a)=\frac{f(z)-f(w)}{z-w}-f'(a)=\int_0^1\big(f'(\zeta(t))-f'(a)\big)\,dt .
$$

Hence \(|g(z,w)-g(a,a)|\le\int_0^1|f'(\zeta(t))-f'(a)|\,dt<\varepsilon\) (the case \(z=w\) is clear). So \(g\) is continuous at \((a,a)\) for every \(a\in\Omega\). Off the diagonal continuity is clear since \(f\) is continuous. ∎
:::

:::thm Theorem (inverse function theorem)
Let \(\varphi\in H(\Omega)\), \(z_0\in\Omega\), \(\varphi'(z_0)\ne0\). Then \(\Omega\) contains a neighborhood \(V\) of \(z_0\) such that

(a) \(\varphi:V\to\varphi(V)\) is one-to-one (and onto),

(b) \(\varphi(V)\) is open,

(c) \(\varphi^{-1}:\varphi(V)\to V\) is holomorphic and \((\varphi^{-1})'(w)=\dfrac{1}{\varphi'(\varphi^{-1}(w))}\).
:::

:::proof (a), (b), (c)
(c) is as in Rudin, *Principles of Mathematical Analysis*, Ch. 5, Ex. 2.

(a) By the lemma there is a neighborhood \(V\) of \(z_0\) such that for all \(z_1\ne z_2\in V\),

$$
|\varphi(z_1)-\varphi(z_2)|\ge\tfrac12|\varphi'(z_0)|\,|z_1-z_2|>0 .
$$

So \(\varphi\) is one-to-one on \(V\).

(b) Let \(a\in V\). Claim: \(\varphi(a)\) is an interior point of \(\varphi(V)\). Choose \(r>0\) with \(\bar D(a;r)\subset V\). Then \(|\varphi(a+re^{i\theta})-\varphi(a)|\ge\frac12|\varphi'(z_0)|r\). Choose \(c<\frac14|\varphi'(z_0)|r\), so that \(|\varphi(a+re^{i\theta})-\varphi(a)|>2c\). Let \(\lambda\in D(\varphi(a);c)\). Then

$$
|\varphi(a+re^{i\theta})-\lambda|\ge|\varphi(a+re^{i\theta})-\varphi(a)|-|\varphi(a)-\lambda|>2c-c=c .
$$

Suppose \(\varphi-\lambda\) has no zero in \(D(a;r)\). By the maximum modulus theorem,

$$
\Big|\frac{1}{\varphi(a)-\lambda}\Big|\le\max_\theta\Big|\frac{1}{\varphi(a+re^{i\theta})-\lambda}\Big|<\frac1c,
$$

so \(|\varphi(a)-\lambda|>c\), contradicting \(\lambda\in D(\varphi(a);c)\). Hence \(\varphi(z')=\lambda\) for some \(z'\in D(a;r)\), i.e. \(D(\varphi(a);c)\subset\varphi(D(a;r))\subset\varphi(V)\). ∎
:::

:::fix 교정
노트의 (a)는 차분몫의 크기를 \(=|\varphi'(z_0)|\)로 적었지만 가까운 점에서 성립하는 것은 \(\ge\frac12|\varphi'(z_0)|\)이다. inverse function의 derivative formula는 \(z_0\)가 아니라 \(w\)에서의 식이다.
:::

:::thm Theorem 10.32 (local mapping property)
Suppose \(\Omega\) is a region, \(f\in H(\Omega)\) non-constant, \(z_0\in\Omega\), \(w_0=f(z_0)\), and \(m\) the multiplicity of the zero of \(f-w_0\) at \(z_0\). Then there are a neighborhood \(V\) of \(z_0\) in \(\Omega\), \(\varphi\in H(V)\) and a neighborhood \(W\) of \(\varphi(z_0)\) such that

(a) \(f(z)=w_0+[\varphi(z)]^m\) on \(V\),

(b) \(\varphi:V\to W\) is bi-holomorphic (\(\varphi\) and \(\varphi^{-1}\) holomorphic).
:::

:::proof
We may assume \(\Omega\) is convex (a disc) and \(f(z)\ne w_0\) for \(z\in\Omega\setminus\{z_0\}\). Then

$$
f(z)=w_0+(z-z_0)^m g(z),\qquad g\in H(\Omega),\ g \text{ has no zero in } \Omega .
$$

So \(g'/g\in H(\Omega)\), and by Theorem 10.14 there is \(h\in H(\Omega)\) with \(h'=g'/g\). Since

$$
(g\,e^{-h})'=g'e^{-h}-gh'e^{-h}=e^{-h}(g'-g\,h')=e^{-h}(g'-g')=0,
$$

\(ge^{-h}=c\) for a constant \(c\ne0\), i.e. \(g=ce^h\). Define

$$
\varphi(z)=(z-z_0)\,\big(c\,e^{h(z)}\big)^{1/m}
$$

(a holomorphic branch: \(c^{1/m}e^{h/m}\)). Then \(\varphi^m(z)=(z-z_0)^m c\,e^{h}=f(z)-w_0\), so (a) holds. Also \(\varphi(z_0)=0\) and \(\varphi'(z_0)\ne0\), so by the inverse function theorem there is an open \(V\ni z_0\) on which \(\varphi\) has a holomorphic inverse \(\varphi^{-1}:\varphi(V)\to V\). ∎
:::

:::fix 교정·보충
노트의 "\(\varphi^m=f\)"는 \(f-w_0\)이고, "\(\varphi'(z_0)=0\)"은 \(\ne0\)이다(0이면 inverse function theorem을 쓸 수 없다). region을 disc로 줄일 수 있는 이유는, theorem이 local이고 비상수 holomorphic function의 zero는 고립되어 있기 때문이다.
:::

:::thm Theorem 10.33 (open mapping theorem)
Suppose \(\Omega\) is a region and \(f\in H(\Omega)\) is non-constant. Then \(f\) is an open mapping.
:::

:::proof
Let \(z_0\in\Omega\) and \(m,V,W,\varphi\) as above. We may assume \(W=D(0;r)\) (어떤 open set은 disc를 품는다). So \(\varphi:V\to D(0;r)\) is bi-holomorphic, \(V\) a neighborhood of \(z_0\), and

$$
f(z_0)\in f(V)=f(z_0)+D(0;r)^m=f(z_0)+D(0;r^m)=D(f(z_0);r^m)\subset f(\Omega)
$$

(\(m\)제곱 map은 radius \(r\) disc를 radius \(r^m\) disc 위로 보낸다). So \(f(z_0)\) is an interior point of \(f(\Omega)\). Hence \(f(\Omega)\) is open. ∎
:::

:::thm Theorem
If \(f\in H(\Omega)\) is one-to-one on \(\Omega\), then \(f'(z)\ne0\) for all \(z\in\Omega\).
:::

:::proof
Suppose \(f'(z_0)=0\). \(f\) is non-constant, and \(f-f(z_0)\) has a zero of order \(m\ge2\) at \(z_0\). By 10.32, \(f=f(z_0)+\varphi^m\) near \(z_0\) with \(\varphi\) bi-holomorphic onto a disc \(D(0;r)\). The map \(\zeta\mapsto\zeta^m\) takes the same value at the \(m\ge2\) points \(\zeta e^{2\pi ik/m}\), so \(f\) is not one-to-one — a contradiction. ∎
:::

:::fix 교정
노트의 증명은 \(f(z)-f(a)=(z-a)f'(z_0)\) 꼴의 **mean value theorem**를 쓴다. mean value theorem은 complex function에서는 성립하지 않는다(예: \(e^{2\pi iz}\)). 위와 같이 10.32로 증명한다.
:::
