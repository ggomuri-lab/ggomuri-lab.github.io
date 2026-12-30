---
chapter: Chapter 11. Harmonic Functions
title: 11.9 The Arzelà–Ascoli Theorem
---
:::thm Theorem 11.28 (Arzelà–Ascoli)
Let \(X\) be a separable metric space, \(Y\) a complete metric space, and \(\mathcal F\) an **equicontinuous** family of functions \(f:X\to Y\). Suppose that for each \(x\in X\), \(\overline{\{f(x):f\in\mathcal F\}}\) is compact in \(Y\). Then every sequence \(\{f_n\}\subset\mathcal F\) has a subsequence \(\{f_{n_j}\}\) which converges uniformly on each compact subset of \(X\).

(원래는 countable set에서 가능하지만, equicontinuity가 있어서 \(X\)의 countable dense set에서만 생각하면 된다.)
:::

:::note 보충
여기서 equicontinuous는 \(\varepsilon\)에 대한 \(\delta\)를 점 \(x\)와 function \(f\)에 무관하게 잡을 수 있다는 뜻이다.
:::

:::proof diagonal 논법
Let \(E=\{x_1,x_2,\dots\}\) be a countable dense subset of \(X\). Since \(\overline{\{f(x_1)\}}\) is compact, there is a subsequence \(\{f_{1,n}\}\) of \(\{f_n\}\) such that \(\{f_{1,n}(x_1)\}\) converges (in a metric space, compact \(\iff\) sequentially compact: every sequence has a convergent subsequence).

Next there is \(\{f_{2,n}\}\subset\{f_{1,n}\}\) such that \(\{f_{2,n}(x_2)\}\) converges (따라서 \(x_1,x_2\)에서 convergence). Continuing,

| subsequence | converge하는 점 |
|---|---|
| \(f_{1,1},f_{1,2},f_{1,3},\dots\) | \(x_1\) |
| \(f_{2,1},f_{2,2},f_{2,3},\dots\) | \(x_1,x_2\) |
| \(f_{3,1},f_{3,2},f_{3,3},\dots\) | \(x_1,x_2,x_3\) |

The **diagonal** sequence \(f_{1,1},f_{2,2},f_{3,3},\dots\) is a subsequence of \(\{f_n\}\) which converges at every \(x_j\).
:::

:::proof 모든 점에서 convergence
Let \(\{f_{n_j}\}\) convergence at every \(y\in E\). Let \(x\in X\), \(\varepsilon>0\). By equicontinuity there is \(\delta>0\) such that

$$
d(x,y)<\delta\;\Longrightarrow\;\rho(f_{n_j}(x),f_{n_j}(y))<\varepsilon
$$

(\(d\): metric of \(X\), \(\rho\): metric of \(Y\)). By density choose \(y\in E\) with \(d(x,y)<\delta\). Then

$$
\rho(f_{n_j}(x),f_{n_k}(x))\le\rho(f_{n_j}(x),f_{n_j}(y))+\rho(f_{n_j}(y),f_{n_k}(y))+\rho(f_{n_k}(y),f_{n_k}(x))<2\varepsilon+\rho(f_{n_j}(y),f_{n_k}(y)),
$$

and the last term is small since \(f_{n_j}(y)\) converges. So \(\{f_{n_j}(x)\}\) is Cauchy in \(Y\), and by completeness it converges.
:::

:::proof uniform convergence
Let \(f(x)=\lim_{j\to\infty}f_{n_j}(x)\). Fix \(x\in X\), \(\varepsilon>0\), and let \(B_x=D(x;\delta)\) with \(\delta\) as above. For \(y\in B_x\),

$$
\rho(f_{n_j}(y),f(y))\le\rho(f_{n_j}(y),f_{n_j}(x))+\rho(f_{n_j}(x),f(x))+\rho(f(x),f(y)).
$$

The first term is \(<\varepsilon\) (equicontinuity), the second is \(<\varepsilon\) for \(j\ge N\) (convergence), and the third is \(\lim_j\rho(f_{n_j}(x),f_{n_j}(y))\le\varepsilon\) (continuity of \(\rho\)). Hence \(\rho(f_{n_j}(y),f(y))\le3\varepsilon\) for \(j\ge N\), \(y\in B_x\): \(f_{n_j}\rightrightarrows f\) on \(B_x\). A compact set is covered by finitely many such balls, so \(f_{n_j}\to f\) u.o.c.s. of \(X\). ∎
:::

:::thm Theorem 11.29
Let \(X\) be a separable Banach space and \(\Lambda_n\in X^*\) with \(\|\Lambda_n\|\le M\) \((n=1,2,3,\dots)\). Then there is a subsequence \(\{\Lambda_{n_j}\}\) such that

$$
\Lambda x:=\lim_{j\to\infty}\Lambda_{n_j}x
$$

exists for every \(x\in X\) (\(\Lambda\) is the weak limit of \(\Lambda_{n_j}\)). Moreover \(\Lambda\in X^*\) and \(\|\Lambda\|\le M\).
:::

:::proof
\(\{\Lambda_n\}\) is uniformly bounded, hence equicontinuous: \(|\Lambda_nx-\Lambda_ny|\le M\|x-y\|\). For each \(x\), \(|\Lambda_n x|\le\|\Lambda_n\|\,\|x\|\le M\|x\|\), so \(\overline{\{\Lambda_nx\}}\) is compact in \(\mathbb C\) (bounded). \(X\) is separable and \(\mathbb C\) complete, so by Arzelà–Ascoli there is \(\{\Lambda_{n_j}\}\) such that \(\lim_j\Lambda_{n_j}x\) exists for all \(x\in X\). The limit is linear, and \(|\Lambda x|\le M\|x\|\). ∎
:::
