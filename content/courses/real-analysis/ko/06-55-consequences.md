:::thm 6.12 Polar decomposition
\(\mu\)를 \(X\) 위의 complex measure라 하자. 모든 \(x\in X\)에서 \(|h(x)|=1\)이고 \(d\mu=h\,d|\mu|\)인 measurable \(h\)가 있다.
:::

:::proof \(h\) exists and \(|h|\ge1\)
\(|\mu(E)|\le|\mu|(E)\)이므로 \(\mu\ll|\mu|\)이고, \(|\mu|\)는 finite positive measure이다. Radon–Nikodym에 의해 \(\mu(E)=\int_Eh\,d|\mu|\)인 \(h\in L^1(|\mu|)\)가 있다. \(A_r=\{|h|<r\}\), \(\{E_j\}\)를 \(A_r\)의 partition이라 하면

$$
\sum_j|\mu(E_j)|=\sum_j\Big|\int_{E_j}h\,d|\mu|\Big|\le\sum_jr\,|\mu|(E_j)=r\,|\mu|(A_r).
$$

즉 \(|\mu|(A_r)\le r\,|\mu|(A_r)\)이다. \(r<1\)이면 \(|\mu|(A_r)=0\)이다. 따라서 a.e. \(|h|\ge1\).
:::

:::proof \(|h|\le1\)
\(|\mu|(E)>0\)이면

$$
\Big|\frac{1}{|\mu|(E)}\int_Eh\,d|\mu|\Big|=\frac{|\mu(E)|}{|\mu|(E)}\le1.
$$

closed unit disc를 \(S\)로 하여 Theorem 1.40을 쓰면 a.e. \(|h|\le1\)이다. 따라서 \(B=\{|h|\ne1\}\)은 \(|\mu|(B)=0\)이다. \(B\)에서 \(h=1\)로 다시 정의한다. ∎
:::

:::fix 교정
노트는 \(\int_Bh\,d|\mu|=0\)에서 "\(B\)에서 \(h=1\)"이 따라 나온다고 적었다. 따라 나오는 것이 아니라, \(B\)가 null set이므로 \(h=1\)로 **다시 정의**하는 것이다.
:::

:::thm 6.13
\(\mu\)를 positive measure, \(g\in L^1(\mu)\), \(\lambda(E)=\int_Eg\,d\mu\)라 하자. 그러면

$$
|\lambda|(E)=\int_E|g|\,d\mu\qquad(E\in\mathfrak M).
$$
:::

:::thm 6.14 Hahn decomposition
\(\mu\)를 \(X\) 위의 real measure라 하자. \(A\cup B=X\), \(A\cap B=\emptyset\)이고 다음을 만족하는 \(A,B\in\mathfrak M\)이 있다.

$$
\mu^+(E)=\mu(A\cap E),\qquad\mu^-(E)=-\mu(B\cap E)\qquad(E\in\mathfrak M).
$$
:::
