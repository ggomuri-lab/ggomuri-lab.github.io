:::note Recall (RCA, Chapter 2, p. 50)
\(k\)-cell \(W=\{x\in\mathbb R^k: \alpha_i<\xi_i<\beta_i\}\)에 대해 \(\operatorname{vol}(W)=\prod_{i=1}^{k}(\beta_i-\alpha_i)\)라 하자. Lebesgue measure \(m=m_k\)는 \(m(W)=\operatorname{vol}(W)\)를 만족한다(Theorem 2.20).
:::

:::thm Lemma 7.3
\(W=\bigcup_{i=1}^{N}B(x_i,r_i)\)이면 다음을 만족하는 \(S\subset\{1,\dots,N\}\)가 있다.

1. (a) \(i\in S\)인 ball \(B(x_i,r_i)\)들은 disjoint이다.
2. (b) \(W\subset\bigcup_{i\in S}B(x_i,3r_i)\).
3. (c) \(m(W)\le3^k\sum_{i\in S}m(B(x_i,r_i))\).
:::

:::proof (a) the selection
ball \(B_i=B(x_i,r_i)\)를 \(r_1\ge r_2\ge\dots\ge r_N\)이 되도록 나열한다. \(i_1=1\)로 두고 \(B_{i_1}\)과 만나는 \(j>i_1\)의 \(B_j\)를 모두 버린다. 남은 첫 번째 ball을 \(B_{i_2}\)라 하고, \(B_{i_2}\)와 만나는 \(j>i_2\)의 \(B_j\)를 버린다. 가능한 동안 계속한다. 유한 번 뒤에 \(S=\{i_1,i_2,\dots\}\)를 얻는다.
:::

:::proof (b), (c)
(b) 버려진 모든 \(B_j\)는 \(r_j\le r_i\)인 어떤 \(B_i\), \(i\in S\),와 만난다. \(y\in B_j\), \(z\in B_j\cap B_i\)라 하면

$$
|y-x_i|\le|y-x_j|+|x_j-z|+|z-x_i|<r_j+r_j+r_i\le3r_i,
$$

따라서 \(B_j\subset B(x_i,3r_i)\).

(c) \(m(B(x,3r))=3^km(B(x,r))\)이므로

$$
m(W)\le\sum_{i\in S}m(B(x_i,3r_i))=3^k\sum_{i\in S}m(B(x_i,r_i)).\quad∎
$$
:::

:::thm 7.4 Hardy–Littlewood maximal theorem
\(\mu\)가 \(\mathbb R^k\) 위의 complex Borel measure이고 \(\lambda>0\)이면

$$
m(\{M\mu>\lambda\})\le3^k\lambda^{-1}\|\mu\|,
$$

여기서 \(\|\mu\|=|\mu|(\mathbb R^k)\)이다.
:::

:::proof
\(K\)를 open set \(\{M\mu>\lambda\}\)의 compact subset이라 하자. 각 \(x\in K\)는 \(|\mu|(B)>\lambda\,m(B)\)인 open ball \(B\)의 중심이다. 이런 ball 유한 개가 \(K\)를 덮고, Lemma 7.3에 의해 다음을 만족하는 disjoint subcollection \(\{B_1,\dots,B_n\}\)이 있다.

$$
m(K)\le3^k\sum_{i=1}^{n}m(B_i)\le3^k\lambda^{-1}\sum_{i=1}^{n}|\mu|(B_i)\le3^k\lambda^{-1}\|\mu\|.
$$

\(K\)에 대해 supremum을 취하면 정리를 얻는다. ∎
:::

거칠게 말해 measure의 maximal function은 큰 집합에서 클 수 없다: \(\lambda\to\infty\)이면 \(m(\{M\mu>\lambda\})\to0\)이다.

:::fix 교정
노트는 \(\lambda\)를 "positive measure"라고 적었는데 양수이다. Lemma 7.3 (c)의 \(m(W)=\sum m(B_i)\)는 \(\le\)이다.
:::

:::def 7.5 Weak L¹
\(f\in L^1(\mathbb R^k)\), \(\lambda>0\)이면

$$
m(\{|f|>\lambda\})\le\lambda^{-1}\|f\|_1,
$$

이는 \(A=\{|f|>\lambda\}\)에서 \(\lambda\chi_A\le|f|\chi_A\)이기 때문이다. \(\lambda\,m(\{|f|>\lambda\})\)가 \(\lambda>0\)의 bounded function인 measurable \(f\)를 **weak \(L^1\)**에 속한다고 한다.
:::

:::def The maximal function of f
\(f\in L^1(\mathbb R^k)\)에 대해 \(Mf:\mathbb R^k\to[0,\infty]\)를 다음으로 정의한다.

$$
(Mf)(x)=\sup_{0<r<\infty}\frac{1}{m(B_r)}\int_{B(x,r)}|f|\,dm,
$$

여기서 \(B_r=B(x,r)\)이다(중심이 중요하지 않을 때의 표기). \(f\)를 measure \(d\mu=f\,dm\)과 동일시하면 이는 \(M\mu\)와 같다. 따라서 Theorem 7.4에 의해

$$
m(\{Mf>\lambda\})\le3^k\lambda^{-1}\|f\|_1\qquad(\lambda>0).
$$
:::

:::fix 교정
노트의 마지막 부등식은 \(3^{-k}\)로 적혀 있는데 \(3^k\)이다.
:::
