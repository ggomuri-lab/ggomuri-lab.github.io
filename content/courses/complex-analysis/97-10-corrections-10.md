---
chapter: Review Notes
title: Corrections in Chapter 10
---
:::fix 10.1 Complex Differentiation and Holomorphic Functions
노트에는 몫의 derivative가 \((f'g+fg')/g^2\)로 적혀 있다. numerator의 sign은 \(-\)이다.
:::

:::fix 10.2 Power Series
노트의 (ii)에는 \(\mathbb C\setminus\bar D(a;r)\)로 적혀 있다. divergence region은 radius \(R\)의 closed disc 바깥이다.
:::

:::fix 10.2 Power Series
노트에는 absolute value 기호가 생략돼 있다. \(c_n\)과 \(z-a\)는 complex number이므로 \(|c_n|\), \(|z-a|\)로 적어야 inequality가 성립한다.
:::

:::fix 10.3 Holomorphic Functions Defined by Integrals
\(\mu\)가 complex measure이므로 coefficient의 upper bound는 \(\mu(X)\)가 아니라 total variation \(|\mu|(X)\)로 적는다.
:::

:::fix 10.4 Integration over Paths
노트의 마지막 줄은 \(=\int_\gamma f\,dz\)로 적혀 마이너스 sign이 빠졌다.
:::

:::fix 10.4 Integration over Paths
노트의 \(\ell(\gamma)=b-a\)는 \(|b-a|\)이고, \(\gamma_1\)의 numerator \(a(\beta-1)\)은 \(a(\beta-t)\)이다. 그래야 \(\gamma_1(\alpha)=a\), \(\gamma_1(\beta)=b\)가 된다.
:::

:::fix 10.5 The Index (Winding Number)
노트에는 \(n\in\mathbb N\), \(\varphi'/\varphi=\gamma'/(\gamma-s)\), "\(\varphi(t)=1\) for all \(t\)"로 적혀 있다. \(n\)은 정수(\(\mathbb Z\))이고 denominator는 \(\gamma-z\)이며, 1이 되는 것은 \(t=1\)에서의 \(\varphi(1)\)이다.
:::

:::fix 10.5 The Index (Winding Number)
노트는 두 번째 경우를 \(|z-a|\ge r\)로 적었지만, \(|z-a|=r\)인 점은 path 위에 있어 winding number가 정의되지 않는다.
:::

:::fix 10.6 Local Cauchy Theorem: Triangles
노트의 마지막 식은 \(2\pi i\operatorname{Ind}_\gamma(-z)\), \((0\in\gamma^*)\)로 적혀 있다. \(1/z\)의 integral은 원점의 winding number이며, 원점이 path 위에 있으면 안 된다.
:::

:::fix 10.6 Local Cauchy Theorem: Triangles
노트는 분해식에서 constant term \(f(z_0)\)를 생략하고 \(\partial\Delta\)와 \(\partial\Delta_n\)을 섞어 적었다. 위와 같이 \(\partial\Delta_n\) 위에서 polynomial 부분을 없앤다.
:::

:::fix 10.8 Cauchy's Integral Formula
노트의 일반 formula에는 \(n!\)이 빠져 있다. integral을 \(z\)에 대해 \(n\)번 differentiate하면 \(n!\)이 나온다.
:::

:::fix 10.9 Power Series Representation and Morera's Theorem
노트의 손글씨 주석은 "clockwise"으로 읽히는데, \(t\)가 증가할 때 \(a+re^{it}\)는 counterclockwise로 돈다.
:::

:::fix 10.9 Power Series Representation and Morera's Theorem
노트는 \(F'=f\)에서 증명을 끝낸다. \(f\)가 holomorphic이라는 결론에는 "holomorphic function의 derivative는 holomorphic"(위의 corollary)이 한 번 더 필요하다. 노트의 질문 "open set에는 항상 convex set이 있는가?"의 답: open set의 각 점은 그 안에 들어가는 disc(convex set)을 가진다.
:::

:::fix 10.10 Zeros and the Identity Theorem
노트에는 \(m\ge0\), \(f(z)=f(a)+(z-a)^mg(z)\)로 적혀 있다. \(a\in Z(f)\)이므로 \(f(a)=0\)이고 \(m\ge1\)이다.
:::

:::fix 10.10 Zeros and the Identity Theorem
노트에는 \(z_n\ne z_0\) 조건이 없다. 이 조건이 없으면 \(z_n=z_0\)인 constant sequence로도 가정이 성립해 theorem이 거짓이 된다.
:::

:::fix 10.11 Isolated Singularities
노트의 (c) ⇒ (a)는 \(D'(a;r)\) 안의 점 \(z_0\)에서의 continuity만 써서 local bounded를 얻는다. \(a\) 근처에서 bounded임을 보이려면 확장한 function의 \(a\)에서의 continuity를 써야 한다.
:::

:::fix 10.11 Isolated Singularities
노트는 \(g(a)\ne0\)인 경우의 contradiction을 "\(f\)가 continuous가 아니므로"라고 설명한다. 실제 contradiction은 \(f\)가 \(a\) 근처에서 bounded가 되어 \(a\)가 제거 가능 singularity가 된다는 것이다.
:::

:::fix 10.12 Mean Value Property and Parseval's Identity
노트는 이 단계를 \(f(z)^2=f(z)\cdot f(z)\)로 적었다. 필요한 것은 \(f^2\)가 아니라 \(|f|^2=f\bar f\)이다.
:::

:::fix 10.13 Maximum Modulus Principle and Liouville's Theorem
노트는 "\(M^2\ge|f(0)|^2=\frac{1}{2\pi}\int|f|^2\) (by MVP)"로 적었다. mean value property는 \(f\) 자체에 대한 등식이고 \(|f(0)|^2\)에는 inequality \(\le\)만 성립한다. 필요한 것은 \(M^2\ge\frac1{2\pi}\int|f|^2\)이다.
:::

:::fix 10.13 Maximum Modulus Principle and Liouville's Theorem
노트의 아래로부터의 평가에는 괄호 안이 \(+\)로 되어 있다. lower bound는 triangle inequality에 따라 \(|a_n|\)에서 나머지를 **빼야** 한다.
:::

:::fix 10.14 Uniform Convergence on Compact Sets
노트는 \(\bar D(a;r)\subset\Omega\)만 가정하고 radius \(2r\)인 circle을 쓴다. \(\bar D(a;2r)\subset\Omega\)가 되도록 \(r\)를 잡아야 한다.
:::

:::fix 10.15 The Open Mapping Theorem
노트의 (a)는 차분몫의 크기를 \(=|\varphi'(z_0)|\)로 적었지만 가까운 점에서 성립하는 것은 \(\ge\frac12|\varphi'(z_0)|\)이다. inverse function의 derivative formula는 \(z_0\)가 아니라 \(w\)에서의 식이다.
:::

:::fix 10.15 The Open Mapping Theorem
노트의 "\(\varphi^m=f\)"는 \(f-w_0\)이고, "\(\varphi'(z_0)=0\)"은 \(\ne0\)이다(0이면 inverse function theorem을 쓸 수 없다). region을 disc로 줄일 수 있는 이유는, theorem이 local이고 비상수 holomorphic function의 zero는 고립되어 있기 때문이다.
:::

:::fix 10.15 The Open Mapping Theorem
노트의 증명은 \(f(z)-f(a)=(z-a)f'(z_0)\) 꼴의 **mean value theorem**를 쓴다. mean value theorem은 complex function에서는 성립하지 않는다(예: \(e^{2\pi iz}\)). 위와 같이 10.32로 증명한다.
:::

:::fix 10.17 Homotopy and the Deformation Theorem
노트는 \(\delta_{k-1}\)과 \(\delta_k\)를 비교하는 자리에서 \(|\frac in-\frac{i-1}n|+|\frac kn-\frac kn|=\frac1n\)로 적었다. 비교해야 하는 것은 \(t\) 방향의 두 층 \((k-1)/n,\ k/n\)이다.
:::

:::fix 10.18 Meromorphic Functions and the Residue Theorem
노트는 \(B\)가 infinite set이면 limit point \(z_0\)가 있고 \(z_0\)를 포함하는 \(W\)의 component를 잡는다. limit point가 \(\Gamma^*\) 위에 있을 수 있고, \(z_0\)가 \(A\)에 속한다는 보장도 없다. 위처럼 \(\Omega\) 안의 compact set \(K\)를 쓰면 두 경우가 함께 처리된다.
:::

:::fix 10.19 The Argument Principle and Rouché's Theorem
노트의 (b)는 \(g\in H(\Omega)\)만 적었다. \(f\)가 meromorphic이면 (a)가 주는 값은 \(N_f-P_f\)이므로, \(N_f=N_g\)라고 쓰려면 \(f\)도 holomorphic이어야 한다.
:::

:::fix Exercise 10.2 A Vanishing Coefficient at Every Center
노트에는 \(c_{k_0}=k_0!\,f^{(k_0)}(a)\)로 적혀 있다. \(c_{k_0}=f^{(k_0)}(a)/k_0!\)이다.
:::

:::fix Exercise 10.5 Pointwise to Uniform Convergence
노트는 \(z,w\in D(a;\delta)\)에서 \(|f_n(z)-f_n(w)|\le\frac{M}{r}|z-a|\)로 적었다. 위 부등식은 중심 \(a\)와의 차에 대한 것이므로 두 번 써야 하고, 그래서 \(\delta\)에 \(2\)가 들어간다. 둘째 풀이는 점마다 DCT를 쓴 뒤 균등수렴을 결론 내리는데, 위처럼 \(z\)에 무관한 상계를 먼저 잡아야 균등수렴이 나온다.
:::

:::fix Exercise 10.8 Integrals of Rational Functions
노트는 \(A'=A\cap D(0;t)\)로 적었다. 위쪽 반원의 회전수는 upper half plane의 극에서만 \(1\)이므로, 합은 그 극들만 더한다.
:::

:::fix Exercise 10.9 A Fourier Integral
노트는 \(dm(t)=dt\)로 적었는데 Rudin의 \(m\)은 Lebesgue measure를 \(\sqrt{2\pi}\)로 나눈 것이다. 노트는 정리만 적고 대조 계산은 하지 않아 위에 채웠다. 적분 순서 근거로 적힌 "MVT"는 단조수렴정리(MCT)이다.
:::

:::fix Exercise 10.10 A Contour Integral (with Exercise 10.7)
노트의 공식과 마지막 줄은 \(f^{(n)}(\zeta)/(\zeta-z)\) 꼴로 적혀 있다. 피적분함수는 \(f(\zeta)/(\zeta-z)^{n+1}\)이다. 노트의 증명은 원에 대해서만 적혀 있어, 일반 closed path의 경우를 덧붙였다.
:::

:::fix Exercise 10.11 A Trigonometric Integral
노트는 중간 식의 적분 구간을 \(0\)에서 \(\pi\)까지로 적었다. \(2\pi\)까지이다.
:::

:::fix Exercise 10.12 The Fourier Transform of (sin x / x)²
노트의 방법(아래쪽으로 돌린 경로, \(\varphi_R(t+2)+\varphi_R(t-2)-2\varphi_R(t)\))은 맞지만 상수가 어긋나 \(\pi i(2-t)\) 꼴의 답이 나왔고, \(t=0\)에서 \(0\)이 되었다. 피적분함수가 음이 아니므로 \(t=0\)의 값은 양수여야 한다. \(-\tfrac14\)를 곱해 다시 계산한 답은 위와 같다.
:::

:::fix Exercise 10.16 Holomorphy under the Integral Sign
노트에는 "\(\Omega\)는 \(X\) 안의 open set"으로 적혀 있다. \(\Omega\)는 복소평면의 open set이다.
:::

:::fix Exercise 10.17 Where Three Integrals Are Holomorphic
노트는 \(\Omega_n=\{|\operatorname{Re}z|\le n\}\)를 open set이라고 적었다. open set이 되려면 \(<n\)이어야 한다.
:::

:::fix Exercise 10.20 Hurwitz's Theorem
노트의 (1)은 두 함수의 영점이 "각각 \(1\)개"라고 적었다. 중복도를 센 개수가 같고 \(1\) 이상이라는 것이 맞다.

(2)의 다른 증명은 \(f(\Omega)\subset\overline{\Omega'}\)와 open mapping theorem에서 바로 \(f(\Omega)\subset\Omega'\)를 결론짓는다. 이것은 성립하지 않는다. open set \(f(\Omega)\)는 \(\overline{\Omega'}\)의 interior에 들어갈 뿐이고, \(\Omega'\)가 punctured disc이면 그 interior에는 가운데 점이 포함된다. (1)을 쓰는 위의 증명이 필요하다.
:::

:::fix Exercise 10.21 Counting Fixed Points
노트는 마지막에 "\(f\)의 fixed point는 \(0\)"이라고 결론지었다. Rouché 정리는 영점의 개수만 알려 주고 위치는 알려 주지 않는다. 예를 들어 \(f\equiv\tfrac12\)의 fixed point는 \(\tfrac12\)이다. 답은 "정확히 하나"이다.
:::

:::fix Exercise 10.23 Zeros of the Partial Sums of the Exponential
노트는 균등수렴의 근거로 Dini의 정리를 들었다. Dini의 정리는 실수값의 단조 수열에 대한 것이라 여기에는 쓸 수 없다. 멱급수는 compact set에서 uniformly converge한다는 사실이면 충분하다.
:::
