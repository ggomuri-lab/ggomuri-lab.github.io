---
chapter: Chapter 6. Complex Measures (Rudin)
title: 6.1 Total Variation
---
Let \(\mathfrak M\) be a \(\sigma\)-algebra on a set \(X\). A countable collection \(\{E_i\}\) of members of \(\mathfrak M\) is a **partition** of \(E\) if \(E_i\cap E_j=\emptyset\) for \(i\ne j\) and \(\bigcup_iE_i=E\).

:::def Complex measure
A **complex measure** \(\mu\) on \(\mathfrak M\) is a complex function on \(\mathfrak M\) such that

$$
\mu(E)=\sum_{i=1}^{\infty}\mu(E_i)\qquad(E\in\mathfrak M)
$$

for every partition \(\{E_i\}\) of \(E\).
:::

:::note The problem
Find a positive measure \(\lambda\) which **dominates** a given complex measure \(\mu\), that is, \(|\mu(E)|\le\lambda(E)\) for all \(E\in\mathfrak M\), and keep \(\lambda\) as small as possible. Every solution must satisfy

$$
\lambda(E)=\sum_{i=1}^{\infty}\lambda(E_i)\ge\sum_{i=1}^{\infty}|\mu(E_i)|
$$

for every partition \(\{E_i\}\) of \(E\). So \(\lambda(E)\) is at least the supremum of the sums on the right.
:::

:::def Total variation
The **total variation** (total variation measure) of \(\mu\) is the set function

$$
|\mu|(E)=\sup\sum_{i=1}^{\infty}|\mu(E_i)|\qquad(E\in\mathfrak M),
$$

the supremum being taken over all partitions \(\{E_i\}\) of \(E\). Clearly \(|\mu|(E)\ge|\mu(E)|\), but in general they are not equal.
:::

:::thm 6.2
The total variation \(|\mu|\) of a complex measure \(\mu\) on \(\mathfrak M\) is a positive measure on \(\mathfrak M\).
:::

:::proof \(\ge\)
Let \(\{E_i\}\) be a partition of \(E\in\mathfrak M\) and \(t_i<|\mu|(E_i)\). Each \(E_i\) has a partition \(\{A_{ij}\}\) with \(\sum_j|\mu(A_{ij})|>t_i\). Since \(\{A_{ij}\}\) \((i,j=1,2,\dots)\) is a partition of \(E\),

$$
\sum_it_i\le\sum_i\sum_j|\mu(A_{ij})|\le|\mu|(E).
$$

Taking the supremum over the choices of \(t_i\),

$$
\sum_i|\mu|(E_i)\le|\mu|(E).
$$
:::

:::proof \(\le\)
Let \(\{A_j\}\) be any partition of \(E\). For fixed \(j\), \(\{A_j\cap E_i\}_i\) is a partition of \(A_j\); for fixed \(i\), \(\{A_j\cap E_i\}_j\) is a partition of \(E_i\). Hence

$$
\sum_j|\mu(A_j)|=\sum_j\Big|\sum_i\mu(A_j\cap E_i)\Big|\le\sum_j\sum_i|\mu(A_j\cap E_i)|=\sum_i\sum_j|\mu(A_j\cap E_i)|\le\sum_i|\mu|(E_i).
$$

The order of summation may be changed because the terms are nonnegative (Corollary of Theorem 1.27). This holds for every partition \(\{A_j\}\), so \(|\mu|(E)\le\sum_i|\mu|(E_i)\). Therefore \(|\mu|\) is countably additive. ∎
:::
