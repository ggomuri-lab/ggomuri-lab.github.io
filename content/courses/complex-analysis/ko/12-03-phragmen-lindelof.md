:::note Recall (maximum modulus theorem)
\(\Omega\)가 region, \(f\in H(\Omega)\)라 하자. \(|f|\)가 \(\Omega\) 안에서 local max를 가지면 \(f\)는 constant이다. 더 나아가 \(\Omega\)가 bounded이고 \(f\in H(\Omega)\cap C(\bar\Omega)\)이면 \(\|f\|_{\bar\Omega}=\|f\|_\Omega=\|f\|_{\partial\Omega}\)이다.
:::

:::ex Example: bounded 조건이 필요한 이유
\(\Omega=\{-\tfrac\pi2<\operatorname{Re}z<\tfrac\pi2\}\) (vertical strip, unbounded), \(f(z)=e^{e^{iz}}\)라 하자. 그러면

$$
\big|f(\pm\tfrac\pi2+iy)\big|=\big|\exp\big(e^{-y}(\cos(\pm\tfrac\pi2)+i\sin(\pm\tfrac\pi2))\big)\big|=\big|\exp(\pm ie^{-y})\big|=1\qquad\forall y\in\mathbb R,
$$

이므로 \(\|f\|_{\partial\Omega}=1\)이다. 그러나 \(y\to\infty\)일 때 \(f(-iy)=e^{e^{y}}\to\infty\)이므로 \(\|f\|_\Omega=\infty\)이다.

하지만 조건을 조금 더 넣으면 unbounded일 때도 \(\|f\|_\Omega=\|f\|_{\partial\Omega}\)가 된다.
:::

:::thm Theorem 12.8 (three-lines theorem)
\(\Omega=\{a<\operatorname{Re}z<b\}\), \(f\in H(\Omega)\cap C(\bar\Omega)\)가 \(\bar\Omega\)에서 bounded, \(M(x)=\sup_y|f(x+iy)|\) (\(L_x\) 위의 sup)라 하자. 그러면

$$
M(x)^{b-a}\le M(a)^{b-x}M(b)^{x-a}\qquad(a<x<b).
$$

특히 \(\|f\|_\Omega=\|f\|_{\partial\Omega}\)이다.
:::

:::proof case 1: \(M(a)=M(b)=1\)
\(\varepsilon>0\), \(h_\varepsilon(z)=\dfrac{1}{1+\varepsilon(z-a)}\) \((z\in\bar\Omega)\)라 하자. 그러면

$$
|h_\varepsilon(z)|\le\frac{1}{|\operatorname{Re}(1+\varepsilon(z-a))|}=\frac{1}{1+\varepsilon\operatorname{Re}(z-a)}\le1,\qquad|h_\varepsilon(z)|\le\frac{1}{|\operatorname{Im}(1+\varepsilon(z-a))|}=\frac{1}{\varepsilon|\operatorname{Im}z|},
$$

이고 \(\varepsilon\to0\)일 때 \(h_\varepsilon\to1\)이다. 이제 \(\partial\Omega\)에서 \(|fh_\varepsilon|\le1\)이고

$$
|fh_\varepsilon|\le\frac{\|f\|_{\bar\Omega}}{\varepsilon|\operatorname{Im}z|}.
$$

따라서 \(|\operatorname{Im}z|\ge\|f\|_{\bar\Omega}/\varepsilon\)이면 \(|fh_\varepsilon|\le1\)이다. 남은 rectangle의 boundary에서도 \(\le1\)이므로 maximum modulus에 의해 \(\bar\Omega\)에서 \(|fh_\varepsilon|\le1\)이다. \(\varepsilon\to0\)이면 \(|f|\le1\)이다.
:::

:::proof case 2: \(M(a)>0,\ M(b)>0\)
다음과 같이 두자.

$$
g(z)=M(a)^{\frac{b-z}{b-a}}M(b)^{\frac{z-a}{b-a}}=\exp\Big(\frac{b-z}{b-a}\log M(a)\Big)\exp\Big(\frac{z-a}{b-a}\log M(b)\Big).
$$

\(g\)는 entire, zero free이고, \(x\in[a,b]\)에서 \(|g(x+iy)|=g(x)\ge m=\min(M(a),M(b))>0\)이다 (imaginary part exponent의 absolute value는 \(1\)). 그러면 \(F=f/g\)는 bounded (\(|f/g|\le\|f\|_{\bar\Omega}/m\))이고 \(\|F\|_{L_a},\|F\|_{L_b}\le1\)이다. case 1에 의해 \(\bar\Omega\)에서 \(|f|\le|g|\)이다.
:::

:::proof case 3: \(M(a)=0\) 또는 \(M(b)=0\)
WLOG \(M(a)=0\). Claim: \(f\equiv0\). \(L_a\)에서 \(f=0\)이므로 거기서 \(f\)는 real이고, Schwarz reflection principle (line \(L_a\)에 대해 반사)에 의해

$$
F(z)=\begin{cases}f(z), & z\in L_a\cup\Omega,\\ -\overline{f(2a-\bar z)}, & z\in\Omega_L\cup L_a\end{cases}
$$

는 region \(\Omega_L\cup L_a\cup\Omega\)에서 holomorphic이다 (\(\Omega_L\): \(\Omega\)를 \(L_a\)에 대해 반사한 띠). \(L_a\)에서 \(F\equiv0\)이므로 identity theorem에 의해 \(F\equiv0\)이다. 따라서 \(\Omega\)에서 \(f\equiv0\)이다. ∎
:::

:::fix 교정
노트는 반사식을 \(\overline{f(\bar z)}\)로 적었는데, 그것은 real axis에 대한 반사다. 세로 line \(\operatorname{Re}z=a\)에 대한 반사점은 \(2a-\bar z\)이다. (boundary에서 \(f=0\)이면 sign을 어느 쪽으로 잡아도 붙는다.)
:::

:::note Remark: 일반화된 Schwarz 반사
반사 원리에서 real axis가 꼭 필요한 것은 아니다. line 쪽 region과 curve(analytic curve) 사이에 one-to-one onto holomorphic map \(g\)가 있으면, \(g^{-1}\circ f\)를 line 쪽에서 확장한 뒤 다시 \(g\)로 옮겨서 항상 holomorphic extension을 만들 수 있다.

예: Möbius transformation은 line을 circle로 보낸다. 단위circle에 대한 \(z\)의 symmetric point(inverse point)은 \(1/\bar z\)이고, \(f\)의 반사는 \(1\big/\overline{f(1/\bar z)}\)이다. center \(a\), radius \(r\)인 circle에 대한 symmetric point는 \(a+\dfrac{r^2}{\overline{z-a}}\)이다.
:::

:::thm Theorem 12.9
\(\Omega=\{|\operatorname{Im}z|<\tfrac\pi2\}\) (horizontal strip), \(f\in H(\Omega)\cap C(\bar\Omega)\)라 하자. 다음을 만족하는 \(\alpha\in(0,1)\), \(A<\infty\)가 있고

$$
|f(z)|\le e^{Ae^{\alpha|x|}}\qquad(x=\operatorname{Re}z),
$$

\(|f(x\pm\tfrac{\pi i}{2})|\le1\) \((x\in\mathbb R)\)이라 하자. 그러면 \(\Omega\)에서 \(|f|\le1\)이다.
:::

:::proof
\(\beta\in(\alpha,1)\)를 택한다 (예: \(\beta=\tfrac{\alpha+1}{2}\)). \(\varepsilon>0\)에 대해 다음을 정의한다.

$$
h_\varepsilon(z)=\exp\big(-\varepsilon(e^{\beta z}+e^{-\beta z})\big),\qquad z=x+iy.
$$

그러면

$$
|h_\varepsilon(z)|=\exp\big(-\varepsilon(e^{\beta x}+e^{-\beta x})\cos\beta y\big).
$$

\(|y|\le\tfrac\pi2\)에서 \(\cos\beta y\ge\cos\tfrac{\pi\beta}{2}>0\)이므로 \(\bar\Omega\)에서 \(|h_\varepsilon|<1\)이고, 따라서 \(\partial\Omega\)에서 \(|fh_\varepsilon|\le1\)이다. 또한

$$
|f(z)h_\varepsilon(z)|\le\exp\Big(Ae^{\alpha|x|}-\varepsilon(e^{\beta x}+e^{-\beta x})\cos\tfrac{\beta\pi}{2}\Big)\to0\quad(|x|\to\infty)
$$

\(\alpha<\beta\)이기 때문이다. 따라서 \(\bar\Omega\setminus R\)과 \(\partial R\)에서 \(|fh_\varepsilon|\le1\)인 rectangle \(R\)이 있다. maximum modulus theorem에 의해 \(\bar\Omega\)에서 \(|fh_\varepsilon|\le1\)이다. \(\varepsilon\to0\)이면 \(\Omega\)에서 \(|f|\le1\)이다. ∎
:::
