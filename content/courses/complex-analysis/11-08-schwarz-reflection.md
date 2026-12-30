---
chapter: Chapter 11. Harmonic Functions
title: 11.8 The Schwarz Reflection Principle
---
:::thm Theorem (Schwarz reflection principle: simple version)
Let \(L=(a,b)\subset\mathbb R\), \(\Omega^+\) a region in the upper half plane, \(\Omega^-\) its reflection in the lower half plane (\(\Omega^+,\Omega^-\) symmetric w.r.t. \(\mathbb R\)), and \(\Omega=\Omega^-\cup L\cup\Omega^+\) a region. Let \(f\in H(\Omega^+)\cap C(\Omega^+\cup L)\) be **real on \(L\)**. Then \(f\) has a unique holomorphic extension \(F\) on \(\Omega\), given by

$$
F(z)=\begin{cases}f(z), & z\in\Omega^+\cup L,\\ \overline{f(\bar z)}, & z\in\Omega^-\cup L.\end{cases}
$$
:::

:::proof 유일성과 \(F\in H(\Omega^+\cup\Omega^-)\cap C(\Omega)\)
Uniqueness follows from the identity theorem. Since \(f\) is real on \(L\), the two formulas agree on \(L\), so \(F\in C(\Omega)\).

Holomorphy in \(\Omega^-\): near a point of \(\Omega^+\), \(f(z)=\sum a_n(z-c)^n\). Then

$$
\overline{f(\bar z)}=\overline{\sum a_n(\bar z-c)^n}=\sum\overline{a_n}\,(z-\bar c)^n,
$$

a power series about \(\bar c\in\Omega^-\).
:::

It suffices to show \(\int_{\partial\Delta}F\,dz=0\) for every closed triangle \(\Delta\subset\Omega\) with \(\Delta\cap L\ne\emptyset\) (\(L\)과 겹치지 않는 triangle에서는 이미 \(F\)가 holo).

:::proof Case 1: \(L\cap\Delta\) is one point (a vertex)
Cut off a small triangle \(\Delta_\varepsilon\) at that vertex. The rest of \(\Delta\) does not meet \(L\), so

$$
\int_{\partial\Delta}F\,dz=\int_{\partial\Delta_\varepsilon}F\,dz\qquad\forall\varepsilon>0 .
$$

\(F\) is bounded on \(\Delta\) and the length of \(\partial\Delta_\varepsilon\) goes to \(0\), so the right side \(\to0\).
:::

:::proof Case 2: one side of \(\Delta\) lies on \(L\)
\(\Delta\)를 안쪽으로 조금 밀어 \(L\)과 만나지 않는 triangle \(\Delta_\varepsilon\)를 잡는다(vertex가 \(\Delta\)의 vertex로 convergence). Then \(\int_{\partial\Delta_\varepsilon}F\,dz=0\), and since \(F\) is uniformly continuous on \(\Delta\),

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

:::proof Case 3: the general case
\(\Delta\)를 \(L\)을 따라 자르고, 각 조각을 Case 1과 Case 2의 triangle들로 나눈다. 안쪽 side의 integral은 서로 지워지므로 \(\int_{\partial\Delta}F\,dz=0\).

Therefore \(\int_{\partial\Delta}F\,dz=0\) for all \(\Delta\subset\Omega\), and by Morera's theorem \(F\in H(\Omega)\). ∎
:::
