:::thm Theorem (Schwarz reflection principle: simple version)
\(L=(a,b)\subset\mathbb R\), \(\Omega^+\)를 upper half plane의 region, \(\Omega^-\)를 lower half plane으로의 반사 (\(\Omega^+,\Omega^-\)는 \(\mathbb R\)에 대해 symmetric), \(\Omega=\Omega^-\cup L\cup\Omega^+\)가 region이라 하자. \(f\in H(\Omega^+)\cap C(\Omega^+\cup L)\)이 **\(L\)에서 real**이라 하자. 그러면 \(f\)는 \(\Omega\) 위로의 holomorphic extension \(F\)를 유일하게 가지며

$$
F(z)=\begin{cases}f(z), & z\in\Omega^+\cup L,\\ \overline{f(\bar z)}, & z\in\Omega^-\cup L.\end{cases}
$$
:::

:::proof 유일성과 \(F\in H(\Omega^+\cup\Omega^-)\cap C(\Omega)\)
유일성은 identity theorem에서 나온다. \(f\)가 \(L\)에서 real이므로 두 식은 \(L\)에서 일치하고, 따라서 \(F\in C(\Omega)\)이다.

\(\Omega^-\)에서의 holomorphicity: \(\Omega^+\)의 점 근처에서 \(f(z)=\sum a_n(z-c)^n\)이면

$$
\overline{f(\bar z)}=\overline{\sum a_n(\bar z-c)^n}=\sum\overline{a_n}\,(z-\bar c)^n,
$$

는 \(\bar c\in\Omega^-\) center의 power series이다.
:::

\(\Delta\cap L\ne\emptyset\)인 모든 closed triangle \(\Delta\subset\Omega\)에서 \(\int_{\partial\Delta}F\,dz=0\)임을 보이면 충분하다 (\(L\)과 겹치지 않는 triangle에서는 이미 \(F\)가 holo).

:::proof Case 1: \(L\cap\Delta\)가 한 점 (vertex)
그 vertex에서 작은 triangle \(\Delta_\varepsilon\)를 잘라낸다. \(\Delta\)의 나머지는 \(L\)과 만나지 않으므로

$$
\int_{\partial\Delta}F\,dz=\int_{\partial\Delta_\varepsilon}F\,dz\qquad\forall\varepsilon>0 .
$$

\(F\)는 \(\Delta\)에서 bounded이고 \(\partial\Delta_\varepsilon\)의 length가 \(0\)으로 가므로 우side는 \(\to0\)이다.
:::

:::proof Case 2: \(\Delta\)의 한 side이 \(L\) 위에 있을 때
\(\Delta\)를 안쪽으로 조금 밀어 \(L\)과 만나지 않는 triangle \(\Delta_\varepsilon\)를 잡는다(vertex가 \(\Delta\)의 vertex로 convergence). 그러면 \(\int_{\partial\Delta_\varepsilon}F\,dz=0\)이고, \(F\)가 \(\Delta\)에서 uniformly continuous이므로

$$
\int_{\partial\Delta}F\,dz=\lim_{\varepsilon\to0}\int_{\partial\Delta_\varepsilon}F\,dz=0 .
$$
:::

:::note 노트의 rectangle 계산
한 side \([\alpha,\beta]\)가 \(L\) 위에 있는 rectangle에서는, \(L\)에서 떨어진 부분의 integral이 \(0\)이므로 높이 \(\varepsilon\)인 띠만 남는다:

$$
\int_{\partial(\text{strip})}F\,dz=\int_\alpha^\beta\big[F(x)-F(x+i\varepsilon)\big]dx+i\int_0^\varepsilon\big[F(\beta+it)-F(\alpha+it)\big]dt .
$$

첫 항은 uniform convergence로 \(\to0\). 둘째 항은 \(|F|\le M\)이므로 크기가 \(\varepsilon\cdot2M\to0\) (\(\varepsilon\)은 구간의 length).
:::

:::fix 교정
노트는 triangle의 integral을 그림에서 곧바로 rectangle의 integral \(\int_{\partial\square}\)으로 바꾼다. 두 region의 차이 부분도 \(L\)에 닿으므로 그대로는 성립을 말하기 어렵다. 위의 Case 2는 triangle을 직접 안쪽으로 미는 방법으로 바꿨다.
:::

:::proof Case 3: 일반적인 경우
\(\Delta\)를 \(L\)을 따라 자르고, 각 조각을 Case 1과 Case 2의 triangle들로 나눈다. 안쪽 side의 integral은 서로 지워지므로 \(\int_{\partial\Delta}F\,dz=0\)이다.

따라서 모든 \(\Delta\subset\Omega\)에서 \(\int_{\partial\Delta}F\,dz=0\)이고, Morera's theorem에 의해 \(F\in H(\Omega)\)이다. ∎
:::
