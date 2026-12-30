---
chapter: Chapter 9. Fourier Transforms
title: 9.6 The Plancherel Theorem
---
:::thm 9.13 Plancherel
One can associate to each \(f\in L^2\) a function \(\hat f\in L^2\) so that:

1. (a) if \(f\in L^1\cap L^2\), then \(\hat f\) is the Fourier transform of \(f\);
2. (b) \(\|\hat f\|_2=\|f\|_2\) for every \(f\in L^2\);
3. (c) \(f\mapsto\hat f\) is a Hilbert space isomorphism of \(L^2\) onto \(L^2\);
4. (d) with \(\varphi_A(t)=\int_{-A}^{A}f(x)e^{-ixt}\,dm(x)\) and \(\psi_A(x)=\int_{-A}^{A}\hat f(t)e^{ixt}\,dm(t)\), we have \(\|\varphi_A-\hat f\|_2\to0\) and \(\|\psi_A-f\|_2\to0\) as \(A\to\infty\).
:::

:::proof (a), (b): the function g
Fix \(f\in L^1\cap L^2\), put \(\tilde f(x)=\overline{f(-x)}\) and \(g=f*\tilde f\). Then

$$
g(x)=\int f(x-y)\,\overline{f(-y)}\,dm(y)=\int f(x+y)\,\overline{f(y)}\,dm(y)=(f_{-x},f),
$$

the inner product in \(L^2\) with a translate of \(f\). By Theorem 9.5, \(x\mapsto f_{-x}\) is continuous into \(L^2\), so \(g\) is continuous. By the Schwarz inequality \(|g(x)|\le\|f\|_2^2\), so \(g\) is bounded. Also \(g\in L^1\), since \(f,\tilde f\in L^1\).
:::

:::proof (a), (b): the limit
By Proposition 9.8,

$$
(g*h_\lambda)(0)=\int H(\lambda t)\,\hat g(t)\,dm(t).
$$

By Theorem 9.9 the left side tends to \(g(0)=\|f\|_2^2\). By 9.2(c),(d), \(\hat g=\hat f\cdot\overline{\hat f}=|\hat f|^2\ge0\), and \(H(\lambda t)\uparrow1\) as \(\lambda\to0\). By the monotone convergence theorem the right side tends to \(\int|\hat f|^2dm\). Hence \(\|\hat f\|_2=\|f\|_2\).
:::

:::proof (c): the range is dense
Let \(Y=\{\hat f:f\in L^1\cap L^2\}\subset L^2\). For real \(\alpha\) and \(\lambda>0\) the function \(f(x)=e^{i\alpha x}H(\lambda x)\) is in \(L^1\cap L^2\), and

$$
\hat f(t)=\int H(\lambda x)\,e^{i(\alpha-t)x}\,dm(x)=h_\lambda(\alpha-t).
$$

So \(t\mapsto h_\lambda(\alpha-t)\) belongs to \(Y\). If \(w\in L^2\) is orthogonal to \(Y\), then

$$
(h_\lambda*\bar w)(\alpha)=\int h_\lambda(\alpha-t)\,\overline{w(t)}\,dm(t)=0
$$

for all \(\alpha\). By Theorem 9.10, \(h_\lambda*\bar w\to\bar w\) in \(L^2\), so \(w=0\). Thus \(Y^{\perp}=\{0\}\), and \(Y\) is dense in \(L^2\).
:::

:::proof (c): the isomorphism
The map \(f\mapsto\hat f\) is an \(L^2\)-isometry on the dense set \(L^1\cap L^2\), with dense range \(Y\). By Theorem 4.16 it extends to an isometry of \(L^2\) onto \(L^2\). By the polarization identity

$$
(f,g)=\tfrac14\big(\|f+g\|^2-\|f-g\|^2+i\|f+ig\|^2-i\|f-ig\|^2\big),
$$

an isometry preserves inner products: \((\hat f,\hat g)=(f,g)\) (Parseval).
:::

:::proof (d)
Let \(k_A=\chi_{[-A,A]}\). If \(f\in L^2\), then \(k_Af\in L^1\cap L^2\) and \(\varphi_A=(k_Af)^{\wedge}\). Since \(\|f-k_Af\|_2\to0\), by (b)

$$
\|\hat f-\varphi_A\|_2=\|(f-k_Af)^{\wedge}\|_2\to0 .
$$

For \(\psi_A\), note that \(\psi_A(x)=(k_A\hat f)^{\wedge}(-x)\). For \(f\in L^1\cap L^2\) with \(\hat f\in L^1\), the inversion theorem says \((\hat f)^{\wedge}(-x)=f(x)\). Such \(f\) are dense in \(L^2\) and both sides are isometries in \(f\), so this holds for every \(f\in L^2\). Hence

$$
\|f-\psi_A\|_2=\|\hat f-k_A\hat f\|_2\to0.\quad∎
$$
:::

:::fix 교정
노트는 \(\psi_A=(k_A\hat f)^{\wedge}\)라고 적고 (b)만으로 끝냈다. \(\psi_A\)의 지수는 \(e^{+ixt}\)이므로 \(\psi_A(x)=(k_A\hat f)^{\wedge}(-x)\)이고, \((\hat f)^{\wedge}(-x)=f(x)\)를 따로 보여야 한다. 또 (c)의 Note는 \(Y\)가 subspace일 때 \(Y\) dense ⇔ \(Y^{\perp}=\{0\}\)이다.
:::

:::thm 9.14
If \(f\in L^2\) and \(\hat f\in L^1\), then

$$
f(x)=\int_{-\infty}^{\infty}\hat f(t)\,e^{ixt}\,dm(t)\qquad\text{a.e.}
$$
:::

:::proof 보충 풀이
By 9.13(d), \(\psi_A\to f\) in \(L^2\), so \(\psi_{A_k}\to f\) a.e. for some \(A_k\to\infty\). Since \(\hat f\in L^1\), the LDCT shows that \(\psi_A(x)\) tends to the right side for every \(x\). ∎
:::
