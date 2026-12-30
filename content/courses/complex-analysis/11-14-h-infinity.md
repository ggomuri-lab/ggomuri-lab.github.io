---
chapter: Chapter 11. Harmonic Functions
title: 11.14 Boundary Values of H∞ Functions
---
:::def Notation

$$
H^\infty=\{\text{bounded holomorphic functions on }\mathbb D\}\ (\subseteq h^\infty(\mathbb D)),\qquad\|f\|_\infty=\sup_{z\in\mathbb D}|f(z)|.
$$

이 norm의 convergence는 uniform convergence므로 \(H^\infty\)는 **Banach space**다.
:::

:::thm Theorem 11.32
For every \(f\in H^\infty(\mathbb D)\):

(a) \(f^*\in L^\infty(\mathbb T)\) and \(\|f\|_\infty=\|f^*\|_\infty\).

(b) If \(f^*=0\) on some arc \(I\subset\mathbb T\), then \(f\equiv0\) on \(\mathbb D\).
:::

:::proof (a)
Recall \(h^\infty(\mathbb D)=P[L^\infty(\mathbb T)]\) (isometric). So there is a unique \(g\in L^\infty(\mathbb T)\) with \(P[g]=f\) and \(\|g\|_\infty=\|f\|_\infty\). By Theorem 11.23, \(f^*=P[g]^*=g\) a.e. Hence \(\|f\|_\infty=\|f^*\|_\infty\).
:::

:::proof (b) 회전시켜 전체 circle을 덮기
Let \(\theta\) be the length (angle) of \(I\) and choose \(n\) so large that \(\dfrac{2\pi}{n}<\theta\). Put \(\omega=e^{2\pi i/n}\) and

$$
F(z)=\prod_{k=1}^{n}f(\omega^kz).
$$

arc \(I\)를 \(2\pi/n\)씩 돌리면 circle 전체를 덮는다. So \(F\in H^\infty\) and \(F^*=0\) a.e. on \(\mathbb T\); by (a), \(F\equiv0\).

Hence some factor \(f(\omega^{k_0}z)\equiv0\), so \(f\equiv0\). (\(f_1f_2\equiv0\)일 때 \(f_1(z_0)\ne0\)인 \(z_0\)가 있으면 그 neighborhood에서 \(f_1\ne0\)이므로 \(f_2=0\)이고, identity theorem으로 \(f_2\equiv0\).) ∎
:::
