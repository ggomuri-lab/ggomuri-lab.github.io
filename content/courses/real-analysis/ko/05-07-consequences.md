:::thm 5.19 Orthogonal functional
\(M\)을 normed space \(X\)의 linear subspace, \(x_0\in X\)라 하자. \(x_0\notin\bar M\)일 필요충분조건은 \(M\)에서 \(f=0\)이고 \(f(x_0)\ne0\)인 \(X\) 위의 bounded linear functional \(f\)가 있는 것이다.

동치로, \(x_0\in\bar M\)일 필요충분조건은 그런 \(f\)가 없는 것이다.
:::

:::proof If such an f exists
\(x_0\in\bar M\)이고 \(M\)에서 \(f=0\)이라 하자. \(x_n\to x_0\)인 \(x_n\in M\)을 택하면 continuity에 의해 \(f(x_0)=\lim f(x_n)=0\)이다. 따라서 \(f(x_0)\ne0\)이면 \(x_0\notin\bar M\).
:::

:::proof If \(x_0\notin\bar M\)
모든 \(x\in M\)에서 \(\|x-x_0\|\ge\delta\)인 \(\delta>0\)가 있다. \(M'=\operatorname{span}\{M,x_0\}\)에서 \(f(x+\lambda x_0)=\lambda\)로 정의한다. \(\lambda\ne0\)이면

$$
\|x+\lambda x_0\|=|\lambda|\,\|x_0+\lambda^{-1}x\|\ge|\lambda|\,\delta,
$$

이므로 \(|f(x+\lambda x_0)|=|\lambda|\le\delta^{-1}\|x+\lambda x_0\|\)이다. 즉 \(\|f\|\le1/\delta\), \(M\)에서 \(f=0\), \(f(x_0)=1\)이다. Hahn–Banach 정리에 의해 \(f\)는 \(X\)로 확장된다. ∎
:::

:::fix 교정
노트는 \(M'\) 위에서 \(f\)를 만든 뒤 바로 끝냈다. \(X\) 전체의 functional이 되려면 Hahn–Banach로 확장해야 한다.
:::

:::thm 5.20 Aligned functional
\(x_0\in X\), \(x_0\ne0\)이면, norm이 \(1\)이고 \(f(x_0)=\|x_0\|\)인 \(X\) 위의 bounded linear functional \(f\)가 있다.
:::

:::proof
\(M=\{\lambda x_0\}\)에서 \(f(\lambda x_0)=\lambda\|x_0\|\)로 두면 \(M\)에서 \(\|f\|=1\)이고, Hahn–Banach 정리가 확장을 준다. ∎
:::
