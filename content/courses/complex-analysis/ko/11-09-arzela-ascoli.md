:::thm Theorem 11.28 (Arzelà–Ascoli)
\(X\)를 separable metric space, \(Y\)를 complete metric space, \(\mathcal F\)를 function \(f:X\to Y\)의 **equicontinuous** family라 하자. 각 \(x\in X\)에서 \(\overline{\{f(x):f\in\mathcal F\}}\)가 \(Y\)에서 compact라 하자. 그러면 모든 sequence \(\{f_n\}\subset\mathcal F\)는 \(X\)의 각 compact subset에서 uniformly converge하는 subsequence \(\{f_{n_j}\}\)를 갖는다.

(원래는 countable set에서 가능하지만, equicontinuity가 있어서 \(X\)의 countable dense set에서만 생각하면 된다.)
:::

:::note 보충
여기서 equicontinuous는 \(\varepsilon\)에 대한 \(\delta\)를 점 \(x\)와 function \(f\)에 무관하게 잡을 수 있다는 뜻이다.
:::

:::proof diagonal 논법
\(E=\{x_1,x_2,\dots\}\)를 \(X\)의 countable dense subset이라 하자. \(\overline{\{f(x_1)\}}\)이 compact이므로 \(\{f_{1,n}(x_1)\}\)이 converge하는 subsequence \(\{f_{1,n}\}\)이 있다 (metric space에서 compact \(\iff\) sequentially compact: 모든 sequence가 converge하는 subsequence를 갖는다).

다음으로 \(\{f_{2,n}(x_2)\}\)가 converge하는 \(\{f_{2,n}\}\subset\{f_{1,n}\}\)이 있다 (따라서 \(x_1,x_2\)에서 convergence). 이를 계속하면

| subsequence | converge하는 점 |
|---|---|
| \(f_{1,1},f_{1,2},f_{1,3},\dots\) | \(x_1\) |
| \(f_{2,1},f_{2,2},f_{2,3},\dots\) | \(x_1,x_2\) |
| \(f_{3,1},f_{3,2},f_{3,3},\dots\) | \(x_1,x_2,x_3\) |

**diagonal** sequence \(f_{1,1},f_{2,2},f_{3,3},\dots\)는 모든 \(x_j\)에서 converge하는 \(\{f_n\}\)의 subsequence이다.
:::

:::proof 모든 점에서 convergence
\(\{f_{n_j}\}\)가 모든 \(y\in E\)에서 converge한다고 하자. \(x\in X\), \(\varepsilon>0\)라 하자. equicontinuity에 의해 \(\delta>0\)가 있어

$$
d(x,y)<\delta\;\Longrightarrow\;\rho(f_{n_j}(x),f_{n_j}(y))<\varepsilon
$$

(\(d\): \(X\)의 metric, \(\rho\): \(Y\)의 metric). density에 의해 \(d(x,y)<\delta\)인 \(y\in E\)를 택한다. 그러면

$$
\rho(f_{n_j}(x),f_{n_k}(x))\le\rho(f_{n_j}(x),f_{n_j}(y))+\rho(f_{n_j}(y),f_{n_k}(y))+\rho(f_{n_k}(y),f_{n_k}(x))<2\varepsilon+\rho(f_{n_j}(y),f_{n_k}(y)),
$$

이고 \(f_{n_j}(y)\)가 converge하므로 마지막 항은 작다. 따라서 \(\{f_{n_j}(x)\}\)는 \(Y\)에서 Cauchy이고, completeness에 의해 converge한다.
:::

:::proof uniform convergence
\(f(x)=\lim_{j\to\infty}f_{n_j}(x)\)라 하자. \(x\in X\), \(\varepsilon>0\)를 고정하고 위의 \(\delta\)로 \(B_x=D(x;\delta)\)라 하자. \(y\in B_x\)에 대해

$$
\rho(f_{n_j}(y),f(y))\le\rho(f_{n_j}(y),f_{n_j}(x))+\rho(f_{n_j}(x),f(x))+\rho(f(x),f(y)).
$$

첫 항은 \(<\varepsilon\) (equicontinuity), 둘째 항은 \(j\ge N\)에서 \(<\varepsilon\) (convergence), 셋째 항은 \(\lim_j\rho(f_{n_j}(x),f_{n_j}(y))\le\varepsilon\) (\(\rho\)의 continuity)이다. 따라서 \(j\ge N\), \(y\in B_x\)에서 \(\rho(f_{n_j}(y),f(y))\le3\varepsilon\), 즉 \(B_x\)에서 \(f_{n_j}\rightrightarrows f\)이다. compact set은 이런 ball 유한 개로 덮이므로 \(X\)에서 \(f_{n_j}\to f\) u.o.c.s.이다. ∎
:::

:::thm Theorem 11.29
\(X\)를 separable Banach space, \(\Lambda_n\in X^*\), \(\|\Lambda_n\|\le M\) \((n=1,2,3,\dots)\)이라 하자. 그러면 모든 \(x\in X\)에서

$$
\Lambda x:=\lim_{j\to\infty}\Lambda_{n_j}x
$$

가 존재하는 subsequence \(\{\Lambda_{n_j}\}\)가 있다 (\(\Lambda\)는 \(\Lambda_{n_j}\)의 weak limit). 또한 \(\Lambda\in X^*\), \(\|\Lambda\|\le M\)이다.
:::

:::proof
\(\{\Lambda_n\}\)은 uniformly bounded이므로 equicontinuous이다: \(|\Lambda_nx-\Lambda_ny|\le M\|x-y\|\). 각 \(x\)에서 \(|\Lambda_n x|\le\|\Lambda_n\|\,\|x\|\le M\|x\|\)이므로 \(\overline{\{\Lambda_nx\}}\)는 \(\mathbb C\)에서 compact (bounded)이다. \(X\)는 separable, \(\mathbb C\)는 complete이므로 Arzelà–Ascoli에 의해 모든 \(x\in X\)에서 \(\lim_j\Lambda_{n_j}x\)가 존재하는 \(\{\Lambda_{n_j}\}\)가 있다. limit는 linear이고 \(|\Lambda x|\le M\|x\|\)이다. ∎
:::
