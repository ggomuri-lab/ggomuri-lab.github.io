---
chapter: Chapter 11. Harmonic Functions
title: 11.2 Harmonic Functions
---
:::ex 예 (1): \(\bar z\)가 남는가
\(f(x,y)=2xy=2\cdot\dfrac{z+\bar z}{2}\cdot\dfrac{z-\bar z}{2i}\): \(\bar z\)가 살 수 있다 \(\Rightarrow\) not holomorphic.

\(f(x,y)=x^2-y^2+2ixy=z^2\) \(\Rightarrow\) holomorphic.
:::

:::ex 예 (2): \(C^1\)이 빠지면

$$
f(z)=\begin{cases}e^{-1/z^4}, & z\ne0,\\ 0, & z=0\end{cases}
$$

is not continuous at \(0\). But \(\bar\partial f=0\) on \(\mathbb C\setminus\{0\}\), and \(\bar\partial f(0)=0\) from the definition (\(x\)축, \(y\)축 방향의 partial derivative가 모두 \(0\)). So \(\bar\partial f=0\) on all of \(\mathbb C\), but \(f\) is **not entire**. \(C^1\) is a very important condition.
:::

:::note Remark
\(f\in H(\Omega)\Rightarrow\bar\partial f=0\) on \(\Omega\) (\(x,y\) 방향의 limit가 같다). The converse fails in general (\(\because\) no "\(C^1\)").
:::

:::def Definition 11.3 (Laplacian, harmonic function)

$$
\Delta=\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}.
$$

\(f\in C^2(\Omega)\) is **harmonic** on \(\Omega\) iff \(\Delta f\equiv0\) on \(\Omega\); equivalently, writing \(f=u+iv\) with \(u,v\in C^2(\Omega)\), \(\Delta u\equiv0\equiv\Delta v\).
:::

:::note Note
For \(f\in C^2(\Omega)\) we have \(f_{xy}=f_{yx}\), so \(\Delta=4\,\partial\bar\partial\).
:::

:::thm Theorem 11.4
Holomorphic functions are harmonic.
:::

:::proof
\(f\) is holomorphic on \(\Omega\) \(\iff\) \(\bar\partial f=0\) on \(\Omega\) \(\Rightarrow\) \(\Delta f=4\,\partial\bar\partial f=0\) on \(\Omega\) (\(f\in H(\Omega)\)이면 \(f\in C^2\)). So \(f\) is harmonic. ∎
:::

:::fix 교정
노트는 이 theorem을 11.7로 적었는데, 11.7은 뒤의 Poisson integral theorem 번호다. Rudin의 번호로 11.4이다. 또 노트의 \(\Delta f=\partial\bar\partial f\)는 constant 4가 빠진 표기다.
:::
