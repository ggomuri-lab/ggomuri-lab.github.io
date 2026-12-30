---
chapter: Review Notes
title: Corrections in Chapter 11
---
:::fix 11.1 The Cauchy–Riemann Equations
노트의 둘째 식은 \(v_x-u_y=0\)이다. \((u_x+iv_x)+i(u_y+iv_y)\)의 imaginary part는 \(v_x+u_y\)이다.
:::

:::fix 11.2 Harmonic Functions
노트는 이 theorem을 11.7로 적었는데, 11.7은 뒤의 Poisson integral theorem 번호다. Rudin의 번호로 11.4이다. 또 노트의 \(\Delta f=\partial\bar\partial f\)는 constant 4가 빠진 표기다.
:::

:::fix 11.3 The Poisson Kernel
노트의 dominating function은 \(\sup_{|z|=r}|f|\)로 적혀 있다. LDCT에는 \(r\)와 무관한 dominating function이 필요하므로 \(\sup_{\bar{\mathbb D}}|f|\)를 쓴다.
:::

:::fix 11.3 The Poisson Kernel
(6)은 노트에 \(t\in[0,\pi]\)로 적혀 있다. \(t=0\)에서는 \(P_r(0)=\dfrac{1+r}{1-r}\to\infty\)이므로 \(t\ne0\)이어야 한다.
:::

:::fix 11.4 The Poisson Integral
노트의 "\(f\in L^1(\mathbb R)\), \(2\pi\)-periodic"은 그대로는 \(0\)function만 가능하다. 한 주기 위에서 integral 가능하다는 뜻이다.
:::

:::fix 11.4 The Poisson Integral
노트는 마지막에 \(P[f]\in H(\mathbb D)\)를 거쳐 \(h(\mathbb D)\)라고 적었다. \(P[f]\)는 holomorphic function의 **real part**라서 harmonic이지만, 일반적으로 holomorphic은 아니다.
:::

:::fix 11.4 The Poisson Integral
case 1에서 노트는 \(\sum r^{|n|}c_ne^{in\theta}\in H(\mathbb D)\)라고 적었다. 음수 \(n\)의 항은 \(\bar z^{|n|}\)이므로 holomorphic이 아니라 harmonic이다. 또 case 2의 inequality는 "\(P_r\)가 decreasing function"가 아니라 \(P_r>0\)과 integral값 \(1\)에서 나온다.
:::

:::fix 11.6 Harnack's Inequality and Harnack's Theorem
노트는 upper bound의 근거를 \(|e^{it}-z|\ge(1-|z|)^2\)로 적었다. 필요한 것은 \(|e^{it}-z|\ge1-|z|\)이다. 또 "by CIF"라고 적은 식은 Poisson integral formula다.
:::

:::fix 11.7 Converse of the Mean Value Property
노트에는 \(r_n\to0\) 조건이 적혀 있지 않다. 증명에서 "충분히 큰 \(n\)"에 대해 작은 circle이 unit disc 안에 들어가야 하므로 필요하다.
:::

:::fix 11.8 The Schwarz Reflection Principle
노트는 triangle의 integral을 그림에서 곧바로 rectangle의 integral \(\int_{\partial\square}\)으로 바꾼다. 두 region의 차이 부분도 \(L\)에 닿으므로 그대로는 성립을 말하기 어렵다. 위의 Case 2는 triangle을 직접 안쪽으로 미는 방법으로 바꿨다.
:::

:::fix 11.10 Boundary Behavior of Poisson Integrals (Lp)
노트는 \(\|g_k-f\|_p\to\infty\)로 적었는데 \(\to0\)이다. 또 \(\|(v_k)_r-g_k\|_p\to0\)을 \(g_k(re^{it})\)와 Fubini로 계산한 식은 성립하지 않는다. 11.8의 uniform convergence를 쓰면 된다.
:::

:::fix 11.11 Harmonic Hardy Spaces and Poisson Integrals of Measures
노트는 \(P[\mu]=\int P\,\mu(e^{it})\,d\sigma\) \((d\sigma=dt/2\pi)\)로 적어 \(\mu\)를 density function처럼 썼다. 일반 measure는 density가 없으므로 \(d\mu\)로 integrate해야 한다.
:::

:::fix 11.11 Harmonic Hardy Spaces and Poisson Integrals of Measures
노트에는 \(v_r\to f\) as \(r\downarrow0\)으로 적혀 있다. boundary로 가는 것은 \(r\uparrow1\)이다.
:::

:::fix 11.11 Harmonic Hardy Spaces and Poisson Integrals of Measures
노트는 "\((L^p)^*=L^q\) \((1<p\le\infty)\)"라고 적었다. \(p=\infty\)에서는 \((L^\infty)^*\ne L^1\)이다. 필요한 방향은 \((L^q)^*=L^p\)이다.
:::

:::fix 11.12 Nontangential Regions and Maximal Functions
노트는 이 constant을 \(\tan(\theta_\alpha/2)\)로 잡았다. vertex 근처에서는 그 값에 가깝지만 region 전체에서는 성립하지 않는다(예: \(z\)가 \(-\alpha\)에 가까우면 비는 \(2\alpha/(1-\alpha)\)에 가깝고 \(\tan(\theta_\alpha/2)=\alpha/\sqrt{1-\alpha^2}\)보다 크다). \(\alpha\)에만 의존하는 어떤 constant \(\gamma_\alpha\)가 있다는 것으로 충분하다.
:::

:::fix 11.12 Nontangential Regions and Maximal Functions
노트의 (3)은 sup을 \(z\in\Omega_\alpha(e^{it})\)에서 잡는 것으로 적혀 있다. radial maximal function은 radius \(\{re^{it}\}\) 위의 sup이다.
:::

:::fix Exercise 11.1 When Is uv Harmonic?
노트의 (3)은 "\(f\)가 real이라 하면"이라고 가정했다. 일반 \(f\in H(\Omega)\)에 대해 물은 것이므로 위처럼 \(\Delta|f|^2=4|f'|^2\)를 계산해야 한다.
:::

:::fix Exercise 11.2 When f and f² Are Harmonic
노트는 첫 줄을 \(\Delta f^2=\Delta(f\bar f)\)로 적었다. 계산해야 하는 것은 \(f^2\)의 Laplacian이고, 그 결과 \(\partial f\,\bar\partial f=0\)을 얻는다.
:::

:::fix Exercise 11.3 Critical Points of a Harmonic Function
노트는 \(u=\operatorname{Re}f\), \(f\in H(\Omega)\)를 영역 전체에서 쓴다. 이런 \(f\)는 국소적으로만 있다(11.9). \(g=2\partial u\)는 영역 전체에서 holomorphic이므로 그대로 쓸 수 있다.
:::

:::fix Exercise 11.5 The Function log |f|
노트의 둘째 방법은 마지막에 "\(\operatorname{Re}G\in H(\Omega)\)"라고 적었다. \(\operatorname{Re}G\)는 holomorphic이 아니라 harmonic이다. 또 \(G\)는 영역 전체가 아니라 원판마다 잡는다(단순연결이 아니면 전체에서는 없을 수 있다).
:::

:::fix Exercise 11.6 The Area of a Univalent Image
노트는 급수가 \(U\) 전체에서 uniformly converge한다고 적었다. 보장되는 것은 compact subset에서의 균등수렴이고, 위에서처럼 \(r<1\)인 원마다 쓰면 된다.
:::

:::fix Exercise 11.12 Harnack's Inequalities on Compact Sets
노트는 Step 1에서 \(\frac R3u(\zeta_N)\le u(z)\le\frac32Ru(\zeta_N)\)로 적었는데, Harnack 비율은 \(R\)에 비례하지 않고 여기서는 \(\frac13\)과 \(3\)이다. 또 (2)에서 \(u_m-u_n\ge0\)을 가정한 Cauchy 논법은 단조성이 없으면 쓸 수 없고, (1)만으로 충분하다. 반례 \((-1)^n(z-z_0)\)는 실수값이 아니어서 실수부를 쓰는 형태로 바꿨다.
:::

:::fix Exercise 11.13 Sharp Bounds for u(1/2)
노트의 문제에는 \(u>0\)이 빠져 있다. 이 조건이 없으면 \(u(\frac12)\)는 어떤 실수도 될 수 있다. 부등식 오른쪽의 \(u(1)\)은 \(u(0)\)이다.
:::

:::fix Exercise 11.15 Positive Harmonic Functions Vanishing off One Point
노트는 \(\frac{1-|z|^2}{|e^{it}-z|^2}<2\)라는 상계로 LDCT를 쓰고, 그다음 \(\mu=c\,\delta_0\)로 "두었다". 이 핵은 \(r\to1\)에서 유계가 아니고, 증명해야 하는 것은 \(\mu\)가 한 점에만 있다는 사실이다. 위의 Step 2, 3으로 바꿨다.
:::
