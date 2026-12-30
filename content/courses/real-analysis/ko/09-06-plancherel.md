:::thm 9.13 Plancherel
각 \(f\in L^2\)에 다음을 만족하는 \(\hat f\in L^2\)를 대응시킬 수 있다.

1. (a) \(f\in L^1\cap L^2\)이면 \(\hat f\)는 \(f\)의 Fourier transform이다.
2. (b) 모든 \(f\in L^2\)에서 \(\|\hat f\|_2=\|f\|_2\).
3. (c) \(f\mapsto\hat f\)는 \(L^2\)에서 \(L^2\) 위로의 Hilbert space isomorphism이다.
4. (d) \(\varphi_A(t)=\int_{-A}^{A}f(x)e^{-ixt}\,dm(x)\), \(\psi_A(x)=\int_{-A}^{A}\hat f(t)e^{ixt}\,dm(t)\)라 하면 \(A\to\infty\)일 때 \(\|\varphi_A-\hat f\|_2\to0\), \(\|\psi_A-f\|_2\to0\).
:::

:::proof (a), (b): the function g
\(f\in L^1\cap L^2\)를 고정하고 \(\tilde f(x)=\overline{f(-x)}\), \(g=f*\tilde f\)로 둔다. 그러면

$$
g(x)=\int f(x-y)\,\overline{f(-y)}\,dm(y)=\int f(x+y)\,\overline{f(y)}\,dm(y)=(f_{-x},f),
$$

이는 \(f\)의 translate와의 \(L^2\) inner product이다. Theorem 9.5에 의해 \(x\mapsto f_{-x}\)는 \(L^2\)로의 continuous map이므로 \(g\)는 continuous이다. Schwarz inequality에 의해 \(|g(x)|\le\|f\|_2^2\)이므로 \(g\)는 bounded이다. 또 \(f,\tilde f\in L^1\)이므로 \(g\in L^1\)이다.
:::

:::proof (a), (b): the limit
Proposition 9.8에 의해

$$
(g*h_\lambda)(0)=\int H(\lambda t)\,\hat g(t)\,dm(t).
$$

Theorem 9.9에 의해 좌변은 \(g(0)=\|f\|_2^2\)로 간다. 9.2(c),(d)에 의해 \(\hat g=\hat f\cdot\overline{\hat f}=|\hat f|^2\ge0\)이고, \(\lambda\to0\)이면 \(H(\lambda t)\uparrow1\)이다. monotone convergence theorem에 의해 우변은 \(\int|\hat f|^2dm\)으로 간다. 따라서 \(\|\hat f\|_2=\|f\|_2\).
:::

:::proof (c): the range is dense
\(Y=\{\hat f:f\in L^1\cap L^2\}\subset L^2\)라 하자. real \(\alpha\), \(\lambda>0\)에 대해 \(f(x)=e^{i\alpha x}H(\lambda x)\)는 \(L^1\cap L^2\)에 속하고

$$
\hat f(t)=\int H(\lambda x)\,e^{i(\alpha-t)x}\,dm(x)=h_\lambda(\alpha-t).
$$

즉 \(t\mapsto h_\lambda(\alpha-t)\)는 \(Y\)에 속한다. \(w\in L^2\)가 \(Y\)에 orthogonal이면 모든 \(\alpha\)에서

$$
(h_\lambda*\bar w)(\alpha)=\int h_\lambda(\alpha-t)\,\overline{w(t)}\,dm(t)=0
$$

Theorem 9.10에 의해 \(L^2\)에서 \(h_\lambda*\bar w\to\bar w\)이므로 \(w=0\)이다. 따라서 \(Y^{\perp}=\{0\}\)이고 \(Y\)는 \(L^2\)에서 dense이다.
:::

:::proof (c): the isomorphism
\(f\mapsto\hat f\)는 dense set \(L^1\cap L^2\) 위의 \(L^2\)-isometry이고 range \(Y\)가 dense이다. Theorem 4.16에 의해 \(L^2\)에서 \(L^2\) 위로의 isometry로 확장된다. polarization identity

$$
(f,g)=\tfrac14\big(\|f+g\|^2-\|f-g\|^2+i\|f+ig\|^2-i\|f-ig\|^2\big),
$$

에 의해 isometry는 inner product를 보존한다: \((\hat f,\hat g)=(f,g)\) (Parseval).
:::

:::proof (d)
\(k_A=\chi_{[-A,A]}\)라 하자. \(f\in L^2\)이면 \(k_Af\in L^1\cap L^2\)이고 \(\varphi_A=(k_Af)^{\wedge}\)이다. \(\|f-k_Af\|_2\to0\)이므로 (b)에 의해

$$
\|\hat f-\varphi_A\|_2=\|(f-k_Af)^{\wedge}\|_2\to0 .
$$

\(\psi_A\)에 대해서는 \(\psi_A(x)=(k_A\hat f)^{\wedge}(-x)\)임에 주의한다. \(\hat f\in L^1\)인 \(f\in L^1\cap L^2\)에서는 inversion theorem에 의해 \((\hat f)^{\wedge}(-x)=f(x)\)이다. 이런 \(f\)는 \(L^2\)에서 dense이고 양변이 \(f\)에 대해 isometry이므로 모든 \(f\in L^2\)에서 성립한다. 따라서

$$
\|f-\psi_A\|_2=\|\hat f-k_A\hat f\|_2\to0.\quad∎
$$
:::

:::fix 교정
노트는 \(\psi_A=(k_A\hat f)^{\wedge}\)라고 적고 (b)만으로 끝냈다. \(\psi_A\)의 지수는 \(e^{+ixt}\)이므로 \(\psi_A(x)=(k_A\hat f)^{\wedge}(-x)\)이고, \((\hat f)^{\wedge}(-x)=f(x)\)를 따로 보여야 한다. 또 (c)의 Note는 \(Y\)가 subspace일 때 \(Y\) dense ⇔ \(Y^{\perp}=\{0\}\)이다.
:::

:::thm 9.14
\(f\in L^2\), \(\hat f\in L^1\)이면

$$
f(x)=\int_{-\infty}^{\infty}\hat f(t)\,e^{ixt}\,dm(t)\qquad\text{a.e.}
$$
:::

:::proof 보충 풀이
9.13(d)에 의해 \(L^2\)에서 \(\psi_A\to f\)이므로 어떤 \(A_k\to\infty\)에 대해 a.e. \(\psi_{A_k}\to f\)이다. \(\hat f\in L^1\)이므로 LDCT에 의해 \(\psi_A(x)\)는 모든 \(x\)에서 우변으로 간다. ∎
:::
