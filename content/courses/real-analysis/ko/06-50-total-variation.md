\(\mathfrak M\)을 set \(X\) 위의 \(\sigma\)-algebra라 하자. \(\mathfrak M\)의 원소의 countable collection \(\{E_i\}\)가 \(i\ne j\)에서 \(E_i\cap E_j=\emptyset\)이고 \(\bigcup_iE_i=E\)이면 \(E\)의 **partition**이라 한다.

:::def Complex measure
\(\mathfrak M\) 위의 **complex measure** \(\mu\)는 \(E\)의 모든 partition \(\{E_i\}\)에 대해 다음을 만족하는 \(\mathfrak M\) 위의 complex function이다.

$$
\mu(E)=\sum_{i=1}^{\infty}\mu(E_i)\qquad(E\in\mathfrak M)
$$
:::

:::note The problem
주어진 complex measure \(\mu\)를 **dominate**하는, 즉 모든 \(E\in\mathfrak M\)에서 \(|\mu(E)|\le\lambda(E)\)인 positive measure \(\lambda\)를 되도록 작게 찾는다. 모든 해는 \(E\)의 모든 partition \(\{E_i\}\)에 대해 다음을 만족해야 한다.

$$
\lambda(E)=\sum_{i=1}^{\infty}\lambda(E_i)\ge\sum_{i=1}^{\infty}|\mu(E_i)|
$$

따라서 \(\lambda(E)\)는 적어도 우변의 합들의 supremum이다.
:::

:::def Total variation
\(\mu\)의 **total variation** (total variation measure)은 다음 set function이다.

$$
|\mu|(E)=\sup\sum_{i=1}^{\infty}|\mu(E_i)|\qquad(E\in\mathfrak M),
$$

supremum은 \(E\)의 모든 partition \(\{E_i\}\)에 대해 취한다. 분명히 \(|\mu|(E)\ge|\mu(E)|\)이지만 일반적으로 같지는 않다.
:::

:::thm 6.2
\(\mathfrak M\) 위의 complex measure \(\mu\)의 total variation \(|\mu|\)는 \(\mathfrak M\) 위의 positive measure이다.
:::

:::proof \(\ge\)
\(\{E_i\}\)를 \(E\in\mathfrak M\)의 partition, \(t_i<|\mu|(E_i)\)라 하자. 각 \(E_i\)는 \(\sum_j|\mu(A_{ij})|>t_i\)인 partition \(\{A_{ij}\}\)를 갖는다. \(\{A_{ij}\}\) \((i,j=1,2,\dots)\)는 \(E\)의 partition이므로

$$
\sum_it_i\le\sum_i\sum_j|\mu(A_{ij})|\le|\mu|(E).
$$

\(t_i\)의 선택에 대해 supremum을 취하면

$$
\sum_i|\mu|(E_i)\le|\mu|(E).
$$
:::

:::proof \(\le\)
\(\{A_j\}\)를 \(E\)의 임의의 partition이라 하자. \(j\)를 고정하면 \(\{A_j\cap E_i\}_i\)는 \(A_j\)의 partition이고, \(i\)를 고정하면 \(\{A_j\cap E_i\}_j\)는 \(E_i\)의 partition이다. 따라서

$$
\sum_j|\mu(A_j)|=\sum_j\Big|\sum_i\mu(A_j\cap E_i)\Big|\le\sum_j\sum_i|\mu(A_j\cap E_i)|=\sum_i\sum_j|\mu(A_j\cap E_i)|\le\sum_i|\mu|(E_i).
$$

항이 nonnegative이므로 합의 순서를 바꿀 수 있다(Theorem 1.27의 Corollary). 이것이 모든 partition \(\{A_j\}\)에서 성립하므로 \(|\mu|(E)\le\sum_i|\mu|(E_i)\)이다. 그러므로 \(|\mu|\)는 countably additive이다. ∎
:::
