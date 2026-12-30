---
chapter: Review Notes
title: Corrections in Chapter 3
---
:::fix 3.1 Normal Random Variables
노트의 두 번째 식은 \(ae^{Z}\)와 \(\ln\frac bc\)로 적혀 있다. 우변에 \(b\)가 나타나려면 \(ae^{bZ}\)이어야 하고, 로그 안은 \(\frac ac\)이다. 노트에 풀이는 없어 덧붙였다.
:::

:::fix 3.1 Normal Random Variables
노트에는 "MGF가 같으면"이라고만 되어 있다. MGF가 \(0\)의 근방에서 유한해야 한다.
:::

:::fix 3.2 Martingales from Brownian Motion
노트는 그 이유를 "\(W(t)-W(s)\perp W(s)\)"라고 적었다. 필요한 것은 증분이 \(\mathcal F(s)\) 전체와 independent라는 것이다.
:::

:::fix 3.2 Martingales from Brownian Motion
노트의 첫 전개에는 \(-2W(s)(W(t)-W(s))\)로 되어 있는데 부호는 \(+\)이다. 이 항의 조건부 기댓값이 \(0\)이라 결론은 같다.
:::

:::fix 3.2 Martingales from Brownian Motion
노트의 역명제에는 \(X(0)=0\)이 빠져 있다. 예를 들어 \(X=W+1\)은 \(e^{\alpha}\)배가 될 뿐이라 여전히 martingale이지만 Brownian motion이 아니다.
:::

:::fix 3.2 Geometric Brownian Motion and the Call Price
노트는 \(K\)를 spot price라고 적었는데 strike price이다. 또 \(x_0\)의 첫 식에는 \(\frac1\sigma\)이 뒤 항 \((r-\frac12\sigma^2)T\)에 곱해져 있지 않다.
:::

:::fix 3.3 Quadratic Variation
노트는 증분의 분산만 계산했다. Brownian motion임을 보이려면 \(X(0)=0\), 경로의 연속성, 증분의 independence, 정규분포도 확인해야 한다.
:::

:::fix 3.3 Quadratic Variation
노트에는 \(\mathbb E[(W(1)-1)^2]\)로 적혀 있다. \(\mathbb E[(W(1)^2-1)^2]=3-2+1=2\)이다.
:::

:::fix 3.3 Quadratic Variation
노트는 \(\mathbb E[q_h^2]\to\infty\)이므로 미분가능하면 모순이라고 했다. 경로마다의 미분가능성은 \(L^2\) 수렴을 주지 않으므로 이 논법은 성립하지 않는다. 위의 증명은 **고정한** \(t\)에 대한 것이다. "모든 \(t\)에서 동시에 미분불가능(nowhere differentiable)"은 더 강한 정리(Paley–Wiener–Zygmund)이며 여기서는 증명하지 않는다.
:::
