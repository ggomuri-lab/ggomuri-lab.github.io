---
chapter: Chapter 12. The Maximum Modulus Principle
title: 12.3 The Phragmén–Lindelöf Method and the Three-Lines Theorem
---
:::note Recall (maximum modulus theorem)
Let \(\Omega\) be a region and \(f\in H(\Omega)\). If \(|f|\) has a local max in \(\Omega\), then \(f\) is constant. If moreover \(\Omega\) is bounded and \(f\in H(\Omega)\cap C(\bar\Omega)\), then \(\|f\|_{\bar\Omega}=\|f\|_\Omega=\|f\|_{\partial\Omega}\).
:::

:::ex Example: bounded 조건이 필요한 이유
Let \(\Omega=\{-\tfrac\pi2<\operatorname{Re}z<\tfrac\pi2\}\) (vertical strip, unbounded) and \(f(z)=e^{e^{iz}}\). Then

$$
\big|f(\pm\tfrac\pi2+iy)\big|=\big|\exp\big(e^{-y}(\cos(\pm\tfrac\pi2)+i\sin(\pm\tfrac\pi2))\big)\big|=\big|\exp(\pm ie^{-y})\big|=1\qquad\forall y\in\mathbb R,
$$

so \(\|f\|_{\partial\Omega}=1\). But \(f(-iy)=e^{e^{y}}\to\infty\) as \(y\to\infty\), so \(\|f\|_\Omega=\infty\).

하지만 조건을 조금 더 넣으면 unbounded일 때도 \(\|f\|_\Omega=\|f\|_{\partial\Omega}\)가 된다.
:::

:::thm Theorem 12.8 (three-lines theorem)
Let \(\Omega=\{a<\operatorname{Re}z<b\}\), \(f\in H(\Omega)\cap C(\bar\Omega)\) bounded on \(\bar\Omega\), and \(M(x)=\sup_y|f(x+iy)|\) (\(L_x\) 위의 sup). Then

$$
M(x)^{b-a}\le M(a)^{b-x}M(b)^{x-a}\qquad(a<x<b).
$$

In particular \(\|f\|_\Omega=\|f\|_{\partial\Omega}\).
:::

:::proof case 1: \(M(a)=M(b)=1\)
Let \(\varepsilon>0\) and \(h_\varepsilon(z)=\dfrac{1}{1+\varepsilon(z-a)}\) \((z\in\bar\Omega)\). Then

$$
|h_\varepsilon(z)|\le\frac{1}{|\operatorname{Re}(1+\varepsilon(z-a))|}=\frac{1}{1+\varepsilon\operatorname{Re}(z-a)}\le1,\qquad|h_\varepsilon(z)|\le\frac{1}{|\operatorname{Im}(1+\varepsilon(z-a))|}=\frac{1}{\varepsilon|\operatorname{Im}z|},
$$

and \(h_\varepsilon\to1\) as \(\varepsilon\to0\). Now \(|fh_\varepsilon|\le1\) on \(\partial\Omega\), and

$$
|fh_\varepsilon|\le\frac{\|f\|_{\bar\Omega}}{\varepsilon|\operatorname{Im}z|}.
$$

So \(|fh_\varepsilon|\le1\) when \(|\operatorname{Im}z|\ge\|f\|_{\bar\Omega}/\varepsilon\). 남은 rectangle의 boundary에서도 \(\le1\)이므로 maximum modulus로 \(|fh_\varepsilon|\le1\) on \(\bar\Omega\). Let \(\varepsilon\to0\): \(|f|\le1\).
:::

:::proof case 2: \(M(a)>0,\ M(b)>0\)
Let

$$
g(z)=M(a)^{\frac{b-z}{b-a}}M(b)^{\frac{z-a}{b-a}}=\exp\Big(\frac{b-z}{b-a}\log M(a)\Big)\exp\Big(\frac{z-a}{b-a}\log M(b)\Big).
$$

\(g\) is entire, zero free, and \(|g(x+iy)|=g(x)\ge m=\min(M(a),M(b))>0\) for \(x\in[a,b]\) (imaginary part exponent의 absolute value는 \(1\)). Then \(F=f/g\) is bounded (\(|f/g|\le\|f\|_{\bar\Omega}/m\)) and \(\|F\|_{L_a},\|F\|_{L_b}\le1\). By case 1, \(|f|\le|g|\) on \(\bar\Omega\).
:::

:::proof case 3: \(M(a)=0\) or \(M(b)=0\)
WLOG \(M(a)=0\). Claim: \(f\equiv0\). Since \(f=0\) on \(L_a\), the function \(f\) is real there, and by the Schwarz reflection principle (line \(L_a\)에 대해 반사)

$$
F(z)=\begin{cases}f(z), & z\in L_a\cup\Omega,\\ -\overline{f(2a-\bar z)}, & z\in\Omega_L\cup L_a\end{cases}
$$

is holomorphic on the region \(\Omega_L\cup L_a\cup\Omega\) (\(\Omega_L\): \(\Omega\)를 \(L_a\)에 대해 반사한 띠). \(F\equiv0\) on \(L_a\), so by the identity theorem \(F\equiv0\). Hence \(f\equiv0\) on \(\Omega\). ∎
:::

:::fix 교정
노트는 반사식을 \(\overline{f(\bar z)}\)로 적었는데, 그것은 real axis에 대한 반사다. 세로 line \(\operatorname{Re}z=a\)에 대한 반사점은 \(2a-\bar z\)이다. (boundary에서 \(f=0\)이면 sign을 어느 쪽으로 잡아도 붙는다.)
:::

:::note Remark: 일반화된 Schwarz 반사
반사 원리에서 real axis가 꼭 필요한 것은 아니다. line 쪽 region과 curve(analytic curve) 사이에 one-to-one onto holomorphic map \(g\)가 있으면, \(g^{-1}\circ f\)를 line 쪽에서 확장한 뒤 다시 \(g\)로 옮겨서 항상 holomorphic extension을 만들 수 있다.

예: Möbius transformation은 line을 circle로 보낸다. 단위circle에 대한 \(z\)의 symmetric point(inverse point)은 \(1/\bar z\)이고, \(f\)의 반사는 \(1\big/\overline{f(1/\bar z)}\)이다. center \(a\), radius \(r\)인 circle에 대한 symmetric point는 \(a+\dfrac{r^2}{\overline{z-a}}\)이다.
:::

:::thm Theorem 12.9
Let \(\Omega=\{|\operatorname{Im}z|<\tfrac\pi2\}\) (horizontal strip) and \(f\in H(\Omega)\cap C(\bar\Omega)\). Suppose there are \(\alpha\in(0,1)\) and \(A<\infty\) with

$$
|f(z)|\le e^{Ae^{\alpha|x|}}\qquad(x=\operatorname{Re}z),
$$

and \(|f(x\pm\tfrac{\pi i}{2})|\le1\) \((x\in\mathbb R)\). Then \(|f|\le1\) on \(\Omega\).
:::

:::proof
Take \(\beta\in(\alpha,1)\) (예: \(\beta=\tfrac{\alpha+1}{2}\)). For \(\varepsilon>0\) define

$$
h_\varepsilon(z)=\exp\big(-\varepsilon(e^{\beta z}+e^{-\beta z})\big),\qquad z=x+iy.
$$

Then

$$
|h_\varepsilon(z)|=\exp\big(-\varepsilon(e^{\beta x}+e^{-\beta x})\cos\beta y\big).
$$

Since \(\cos\beta y\ge\cos\tfrac{\pi\beta}{2}>0\) for \(|y|\le\tfrac\pi2\), we have \(|h_\varepsilon|<1\) on \(\bar\Omega\), hence \(|fh_\varepsilon|\le1\) on \(\partial\Omega\). Also

$$
|f(z)h_\varepsilon(z)|\le\exp\Big(Ae^{\alpha|x|}-\varepsilon(e^{\beta x}+e^{-\beta x})\cos\tfrac{\beta\pi}{2}\Big)\to0\quad(|x|\to\infty)
$$

since \(\alpha<\beta\). So there is a rectangle \(R\) with \(|fh_\varepsilon|\le1\) on \(\bar\Omega\setminus R\) and on \(\partial R\). By the maximum modulus theorem \(|fh_\varepsilon|\le1\) on \(\bar\Omega\). Let \(\varepsilon\to0\): \(|f|\le1\) on \(\Omega\). ∎
:::
