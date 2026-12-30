\(\Omega\)가 region이고 \(f\in H(\Omega)\)이면 \(f(\Omega)\)는 region이거나 한 점이다.

:::thm Lemma 10.29
\(f\in H(\Omega)\)이고 \(g\)를 \(\Omega\times\Omega\)에서 다음과 같이 정의하면

$$
g(z,w)=\begin{cases}\dfrac{f(z)-f(w)}{z-w}, & w\ne z,\\[4pt] f'(z), & w=z,\end{cases}
$$

\(g\)는 \(\Omega\times\Omega\)에서 continuous이다.
:::

:::proof
\(a\in\Omega\)와 \(\varepsilon>0\)을 고정한다. \(D(a;r)\subset\Omega\)이고 모든 \(\zeta\in D(a;r)\)에서 \(|f'(\zeta)-f'(a)|<\varepsilon\)인 \(r>0\)가 있다. \(z,w\in D(a;r)\), \(\zeta(t)=(1-t)z+tw\)이면 \(0\le t\le1\)에서 \(\zeta(t)\in D(a;r)\)이고 (convexity), \(z\ne w\)일 때 FTC에 의해

$$
g(z,w)-g(a,a)=\frac{f(z)-f(w)}{z-w}-f'(a)=\int_0^1\big(f'(\zeta(t))-f'(a)\big)\,dt .
$$

따라서 \(|g(z,w)-g(a,a)|\le\int_0^1|f'(\zeta(t))-f'(a)|\,dt<\varepsilon\)이다 (\(z=w\)인 경우는 자명). 그러므로 \(g\)는 모든 \(a\in\Omega\)의 \((a,a)\)에서 continuous이다. diagonal 밖에서는 \(f\)가 continuous이므로 분명하다. ∎
:::

:::thm Theorem (inverse function theorem)
\(\varphi\in H(\Omega)\), \(z_0\in\Omega\), \(\varphi'(z_0)\ne0\)이라 하자. 그러면 \(\Omega\)는 다음을 만족하는 \(z_0\)의 neighborhood \(V\)를 포함한다.

(a) \(\varphi:V\to\varphi(V)\)는 one-to-one (그리고 onto),

(b) \(\varphi(V)\)는 open,

(c) \(\varphi^{-1}:\varphi(V)\to V\)는 holomorphic이고 \((\varphi^{-1})'(w)=\dfrac{1}{\varphi'(\varphi^{-1}(w))}\).
:::

:::proof (a), (b), (c)
(c)는 Rudin, *Principles of Mathematical Analysis*, Ch. 5, Ex. 2와 같다.

(a) lemma에 의해 \(z_0\)의 neighborhood \(V\)가 있어 모든 \(z_1\ne z_2\in V\)에서

$$
|\varphi(z_1)-\varphi(z_2)|\ge\tfrac12|\varphi'(z_0)|\,|z_1-z_2|>0 .
$$

따라서 \(\varphi\)는 \(V\)에서 one-to-one이다.

(b) \(a\in V\)라 하자. Claim: \(\varphi(a)\)는 \(\varphi(V)\)의 interior point다. \(\bar D(a;r)\subset V\)인 \(r>0\)를 택한다. 그러면 \(|\varphi(a+re^{i\theta})-\varphi(a)|\ge\frac12|\varphi'(z_0)|r\)이다. \(c<\frac14|\varphi'(z_0)|r\)를 택해 \(|\varphi(a+re^{i\theta})-\varphi(a)|>2c\)가 되게 한다. \(\lambda\in D(\varphi(a);c)\)라 하면

$$
|\varphi(a+re^{i\theta})-\lambda|\ge|\varphi(a+re^{i\theta})-\varphi(a)|-|\varphi(a)-\lambda|>2c-c=c .
$$

\(\varphi-\lambda\)가 \(D(a;r)\)에서 zero를 갖지 않는다고 하자. maximum modulus theorem에 의해

$$
\Big|\frac{1}{\varphi(a)-\lambda}\Big|\le\max_\theta\Big|\frac{1}{\varphi(a+re^{i\theta})-\lambda}\Big|<\frac1c,
$$

이므로 \(|\varphi(a)-\lambda|>c\)가 되어 \(\lambda\in D(\varphi(a);c)\)에 contradiction이다. 따라서 어떤 \(z'\in D(a;r)\)에서 \(\varphi(z')=\lambda\), 즉 \(D(\varphi(a);c)\subset\varphi(D(a;r))\subset\varphi(V)\)이다. ∎
:::

:::fix 교정
노트의 (a)는 차분몫의 크기를 \(=|\varphi'(z_0)|\)로 적었지만 가까운 점에서 성립하는 것은 \(\ge\frac12|\varphi'(z_0)|\)이다. inverse function의 derivative formula는 \(z_0\)가 아니라 \(w\)에서의 식이다.
:::

:::thm Theorem 10.32 (local mapping property)
\(\Omega\)가 region, \(f\in H(\Omega)\)가 non-constant, \(z_0\in\Omega\), \(w_0=f(z_0)\), \(m\)은 \(z_0\)에서 \(f-w_0\)의 zero의 multiplicity라 하자. 그러면 \(\Omega\) 안의 \(z_0\)의 neighborhood \(V\), \(\varphi\in H(V)\), \(\varphi(z_0)\)의 neighborhood \(W\)가 있어

(a) \(V\)에서 \(f(z)=w_0+[\varphi(z)]^m\),

(b) \(\varphi:V\to W\)는 bi-holomorphic (\(\varphi\)와 \(\varphi^{-1}\)가 holomorphic).
:::

:::proof
\(\Omega\)는 convex (disc)이고 \(z\in\Omega\setminus\{z_0\}\)에서 \(f(z)\ne w_0\)라 가정해도 된다. 그러면

$$
f(z)=w_0+(z-z_0)^m g(z),\qquad g\in H(\Omega),\ g \text{ has no zero in } \Omega .
$$

따라서 \(g'/g\in H(\Omega)\)이고 Theorem 10.14에 의해 \(h'=g'/g\)인 \(h\in H(\Omega)\)가 있다.

$$
(g\,e^{-h})'=g'e^{-h}-gh'e^{-h}=e^{-h}(g'-g\,h')=e^{-h}(g'-g')=0,
$$

이므로 constant \(c\ne0\)에 대해 \(ge^{-h}=c\), 즉 \(g=ce^h\)이다. 다음을 정의한다.

$$
\varphi(z)=(z-z_0)\,\big(c\,e^{h(z)}\big)^{1/m}
$$

(holomorphic branch: \(c^{1/m}e^{h/m}\)). 그러면 \(\varphi^m(z)=(z-z_0)^m c\,e^{h}=f(z)-w_0\)이므로 (a)가 성립한다. 또한 \(\varphi(z_0)=0\), \(\varphi'(z_0)\ne0\)이므로 inverse function theorem에 의해 \(\varphi\)가 holomorphic inverse \(\varphi^{-1}:\varphi(V)\to V\)를 갖는 open \(V\ni z_0\)가 있다. ∎
:::

:::fix 교정·보충
노트의 "\(\varphi^m=f\)"는 \(f-w_0\)이고, "\(\varphi'(z_0)=0\)"은 \(\ne0\)이다(0이면 inverse function theorem을 쓸 수 없다). region을 disc로 줄일 수 있는 이유는, theorem이 local이고 비상수 holomorphic function의 zero는 고립되어 있기 때문이다.
:::

:::thm Theorem 10.33 (open mapping theorem)
\(\Omega\)가 region이고 \(f\in H(\Omega)\)가 non-constant라 하자. 그러면 \(f\)는 open mapping이다.
:::

:::proof
\(z_0\in\Omega\)와 위의 \(m,V,W,\varphi\)를 잡는다. \(W=D(0;r)\)라 가정해도 된다 (어떤 open set은 disc를 품는다). 그러면 \(\varphi:V\to D(0;r)\)는 bi-holomorphic이고 \(V\)는 \(z_0\)의 neighborhood이며

$$
f(z_0)\in f(V)=f(z_0)+D(0;r)^m=f(z_0)+D(0;r^m)=D(f(z_0);r^m)\subset f(\Omega)
$$

(\(m\)제곱 map은 radius \(r\) disc를 radius \(r^m\) disc 위로 보낸다). 따라서 \(f(z_0)\)는 \(f(\Omega)\)의 interior point고, \(f(\Omega)\)는 open이다. ∎
:::

:::thm Theorem
\(f\in H(\Omega)\)가 \(\Omega\)에서 one-to-one이면 모든 \(z\in\Omega\)에서 \(f'(z)\ne0\)이다.
:::

:::proof
\(f'(z_0)=0\)이라 하자. \(f\)는 non-constant이고 \(f-f(z_0)\)는 \(z_0\)에서 order \(m\ge2\)인 zero를 갖는다. 10.32에 의해 \(z_0\) 근처에서 \(f=f(z_0)+\varphi^m\)이고 \(\varphi\)는 disc \(D(0;r)\) 위로의 bi-holomorphic이다. map \(\zeta\mapsto\zeta^m\)은 \(m\ge2\)개의 점 \(\zeta e^{2\pi ik/m}\)에서 같은 값을 가지므로 \(f\)는 one-to-one이 아니다. contradiction. ∎
:::

:::fix 교정
노트의 증명은 \(f(z)-f(a)=(z-a)f'(z_0)\) 꼴의 **mean value theorem**를 쓴다. mean value theorem은 complex function에서는 성립하지 않는다(예: \(e^{2\pi iz}\)). 위와 같이 10.32로 증명한다.
:::
