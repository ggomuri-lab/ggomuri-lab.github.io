:::def Definition 10.8 (line integral)
continuous function \(\gamma:[\alpha,\beta]\to\mathbb C\)를 **curve**라 한다. \(\gamma^*=\gamma([\alpha,\beta])\)는 \(\gamma\)의 range이다.

\(\gamma\)가 piecewise \(C^1\) (continuously differentiable)이면 **path**라 한다. 즉 유한 개의 점 \(\alpha=s_0<s_1<\dots<s_n=\beta\)가 있어 각 \(j\)에 대해 \([s_{j-1},s_j]\)로 제한한 \(\gamma\)가 continuous derivative를 갖는다.

\(\gamma(\alpha)=\gamma(\beta)\)인 path를 **closed path**라 한다.

path \(\gamma:[\alpha,\beta]\to\mathbb C\)와 \(f\in C(\gamma^*)\)가 주어질 때

$$
\int_\gamma f(z)\,dz=\int_\alpha^\beta f(\gamma(t))\,\gamma'(t)\,dt
$$

를 \(\gamma\) 위에서 \(f\)의 **line integral**이라 한다.
:::

## 기본 성질

:::thm (1) Parametrization과의 무관성
\(\phi:[a,b]\to[\alpha,\beta]\)가 one-to-one, onto이고 \(\phi(a)=\alpha\), \(\phi(b)=\beta\)라 하자 (그리고 continuously differentiable). 그러면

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

따라서 reparametrization을 해도 integral값은 변하지 않는다.
:::

:::thm (2) Opposite path
path \(\gamma:[\alpha,\beta]\to\mathbb C\)에 대해 \(-\gamma:[-\beta,-\alpha]\to\mathbb C\)를 \((-\gamma)(t)=\gamma(-t)\)로 정의한다. \(\gamma^*=(-\gamma)^*\)이지만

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

여기서 \(\|f\|_{\gamma^*}=\sup_{\gamma^*}|f|\)이고 \(\ell(\gamma)\)는 path \(\gamma\)의 length이다.
:::

## 10.9 Special cases

:::ex (a) Positively oriented circle
\(a\in\mathbb C\), \(r>0\)일 때 path \(\gamma(t)=a+re^{it}\ (0\le t\le2\pi)\)는 center \(a\), radius \(r\)인 positively oriented circle이다.

$$
\int_\gamma f(z)\,dz=ri\int_0^{2\pi}f(a+re^{it})\,e^{it}\,dt,\qquad \ell(\gamma)=2\pi r .
$$
:::

:::ex (b) Oriented interval
\(a,b\in\mathbb C\)에 대해 path \(\gamma(t)=a+(b-a)t\ (0\le t\le1)\)는 oriented interval \([a,b]\)이다. \(\ell(\gamma)=|b-a|\)이고

$$
\int_{[a,b]}f(z)\,dz=(b-a)\int_0^1f(a+(b-a)t)\,dt .
$$

만약

$$
\gamma_1(t)=\frac{a(\beta-t)+b(t-\alpha)}{\beta-\alpha}\qquad(\alpha\le t\le\beta),
$$

로 두면 equivalent path를 얻으며 이것도 \([a,b]\)로 쓴다. \([a,b]\)의 opposite path는 \([b,a]\)이다.
:::

:::fix 교정
노트의 \(\ell(\gamma)=b-a\)는 \(|b-a|\)이고, \(\gamma_1\)의 numerator \(a(\beta-1)\)은 \(a(\beta-t)\)이다. 그래야 \(\gamma_1(\alpha)=a\), \(\gamma_1(\beta)=b\)가 된다.
:::

:::ex (c) Triangle
\(\{a,b,c\}\subset\mathbb C\) (순서 있음), \(\Delta=\Delta(a,b,c)\)를 vertex가 \(a,b,c\)인 triangle (\(a,b,c\)를 포함하는 가장 작은 convex set)이라 하자. 다음과 같이 정의한다.

$$
\int_{\partial\Delta}f:=\int_{[a,b]}f+\int_{[b,c]}f+\int_{[c,a]}f .
$$
:::
