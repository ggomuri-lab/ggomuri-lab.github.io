---
chapter: Chapter 5. Examples of Banach Space Techniques
title: 5.4 Consequences of the Hahn–Banach Theorem
---
:::thm 5.19 Orthogonal functional
Let \(M\) be a linear subspace of a normed space \(X\) and \(x_0\in X\). Then \(x_0\notin\bar M\) iff there is a bounded linear functional \(f\) on \(X\) with \(f=0\) on \(M\) and \(f(x_0)\ne0\).

Equivalently, \(x_0\in\bar M\) iff there is no such \(f\).
:::

:::proof If such an f exists
Suppose \(x_0\in\bar M\) and \(f=0\) on \(M\). Choose \(x_n\in M\) with \(x_n\to x_0\). By continuity \(f(x_0)=\lim f(x_n)=0\). So \(f(x_0)\ne0\) forces \(x_0\notin\bar M\).
:::

:::proof If \(x_0\notin\bar M\)
There is \(\delta>0\) with \(\|x-x_0\|\ge\delta\) for all \(x\in M\). On \(M'=\operatorname{span}\{M,x_0\}\) define \(f(x+\lambda x_0)=\lambda\). For \(\lambda\ne0\),

$$
\|x+\lambda x_0\|=|\lambda|\,\|x_0+\lambda^{-1}x\|\ge|\lambda|\,\delta,
$$

so \(|f(x+\lambda x_0)|=|\lambda|\le\delta^{-1}\|x+\lambda x_0\|\). Thus \(\|f\|\le1/\delta\), \(f=0\) on \(M\) and \(f(x_0)=1\). By the Hahn–Banach theorem \(f\) extends to \(X\). ∎
:::

:::fix 교정
노트는 \(M'\) 위에서 \(f\)를 만든 뒤 바로 끝냈다. \(X\) 전체의 functional이 되려면 Hahn–Banach로 확장해야 한다.
:::

:::thm 5.20 Aligned functional
If \(x_0\in X\), \(x_0\ne0\), there is a bounded linear functional \(f\) on \(X\) of norm \(1\) with \(f(x_0)=\|x_0\|\).
:::

:::proof
On \(M=\{\lambda x_0\}\) let \(f(\lambda x_0)=\lambda\|x_0\|\). Then \(\|f\|=1\) on \(M\), and the Hahn–Banach theorem gives the extension. ∎
:::
