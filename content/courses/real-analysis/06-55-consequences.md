---
chapter: Chapter 6. Complex Measures (Rudin)
title: 6.4 Consequences of the Radon–Nikodym Theorem
---
:::thm 6.12 Polar decomposition
Let \(\mu\) be a complex measure on \(X\). There is a measurable \(h\) with \(|h(x)|=1\) for all \(x\in X\) and \(d\mu=h\,d|\mu|\).
:::

:::proof \(h\) exists and \(|h|\ge1\)
\(\mu\ll|\mu|\) because \(|\mu(E)|\le|\mu|(E)\), and \(|\mu|\) is a finite positive measure. By Radon–Nikodym there is \(h\in L^1(|\mu|)\) with \(\mu(E)=\int_Eh\,d|\mu|\). Let \(A_r=\{|h|<r\}\) and \(\{E_j\}\) a partition of \(A_r\). Then

$$
\sum_j|\mu(E_j)|=\sum_j\Big|\int_{E_j}h\,d|\mu|\Big|\le\sum_jr\,|\mu|(E_j)=r\,|\mu|(A_r).
$$

So \(|\mu|(A_r)\le r\,|\mu|(A_r)\). If \(r<1\), this gives \(|\mu|(A_r)=0\). Hence \(|h|\ge1\) a.e.
:::

:::proof \(|h|\le1\)
If \(|\mu|(E)>0\),

$$
\Big|\frac{1}{|\mu|(E)}\int_Eh\,d|\mu|\Big|=\frac{|\mu(E)|}{|\mu|(E)}\le1.
$$

By Theorem 1.40 with the closed unit disc as \(S\), \(|h|\le1\) a.e. So the set \(B=\{|h|\ne1\}\) has \(|\mu|(B)=0\). Redefine \(h=1\) on \(B\). ∎
:::

:::fix 교정
노트는 \(\int_Bh\,d|\mu|=0\)에서 "\(B\)에서 \(h=1\)"이 따라 나온다고 적었다. 따라 나오는 것이 아니라, \(B\)가 null set이므로 \(h=1\)로 **다시 정의**하는 것이다.
:::

:::thm 6.13
Let \(\mu\) be a positive measure, \(g\in L^1(\mu)\) and \(\lambda(E)=\int_Eg\,d\mu\). Then

$$
|\lambda|(E)=\int_E|g|\,d\mu\qquad(E\in\mathfrak M).
$$
:::

:::thm 6.14 Hahn decomposition
Let \(\mu\) be a real measure on \(X\). There are \(A,B\in\mathfrak M\) with \(A\cup B=X\), \(A\cap B=\emptyset\), such that

$$
\mu^+(E)=\mu(A\cap E),\qquad\mu^-(E)=-\mu(B\cap E)\qquad(E\in\mathfrak M).
$$
:::
