---
chapter: Chapter 4. Itô Integral
title: 4.1 Extension to General Integrands
---
:::note Why \(\mathbb E\big[\int_0^t\alpha^2\,ds\big]<\infty\) matters
Without this condition the Itô integral need not be well defined. Consider

$$
\int_0^t\frac{W(s)}{s}\,dW(s).
$$

\(W(s)/s\) is adapted, but by Fubini

$$
\mathbb E\Big[\int_0^t\Big(\frac{W(s)}{s}\Big)^2ds\Big]=\int_0^ts^{-2}\,\mathbb E[W^2(s)]\,ds=\int_0^t\frac1s\,ds=\infty .
$$
:::

:::note The expectation of \(\int\alpha^2\) for a simple process
Let \(\alpha(t)=\sum_{i=0}^{M}\alpha(t_i)\mathbf 1_{[t_i,t_{i+1})}(t)\) with \(0=t_0<t_1<\dots<t_{M+1}\). Then

$$
\mathbb E\Big[\int_0^t\alpha^2(s)\,ds\Big]=\sum_{i=0}^{M}\mathbb E[\alpha^2(t_i)]\,\big(t\wedge t_{i+1}-t\wedge t_i\big).
$$
:::

:::note Why adaptedness matters
For each \(i\), \(\alpha(t_i)\) is independent of \(W(t\wedge t_{i+1})-W(t\wedge t_i)\). If \(t\le t_i\) the increment is \(0\). If \(t>t_i\) it equals \(W(t\wedge t_{i+1})-W(t_i)\), which is independent of \(\mathcal F(t_i)\), while \(\alpha(t_i)\) is \(\mathcal F(t_i)\)-measurable. Hence

$$
\mathbb E\big[\alpha(t_i)\big(W(t\wedge t_{i+1})-W(t\wedge t_i)\big)\big]=\mathbb E[\alpha(t_i)]\;\mathbb E\big[W(t\wedge t_{i+1})-W(t\wedge t_i)\big]=0 .
$$
:::

:::def Extension of the Itô integral
For a process \(\alpha\) on \([0,T]\times\Omega\) let

$$
\|\alpha\|_{L^2([0,T])}:=\Big(\mathbb E\Big[\int_0^T\alpha^2(s)\,ds\Big]\Big)^{1/2}.
$$

By the Itô isometry, for simple adapted \(\alpha\),

$$
\Big\|\int_0^T\alpha\,dW\Big\|_{L^2(\Omega)}=\|\alpha\|_{L^2([0,T])} .
$$

\(L^2(\Omega)\) is **complete**: every Cauchy sequence converges. Let \(\alpha\) be adapted (not necessarily simple) with \(\|\alpha\|_{L^2([0,T])}<\infty\), and \(\alpha_n\) adapted simple processes with \(\|\alpha_n-\alpha\|_{L^2([0,T])}\to0\). By the isometry \(\int_0^t\alpha_n\,dW\) is Cauchy in \(L^2(\Omega)\), so there is \(X(t)\) with

$$
\Big\|\int_0^t\alpha_n\,dW-X(t)\Big\|_{L^2}\to0 .
$$

We define \(\int_0^t\alpha(s)\,dW(s):=X(t)\).
:::

:::thm 4.1.6 Properties for general integrands
Let \(\alpha\) be adapted to \(\mathcal F(t)\) with \(\mathbb E\big[\int_0^T\alpha^2\,ds\big]<\infty\), and \(X(t)=\int_0^t\alpha\,dW\).

1. \(X(t)\) is a martingale with respect to \(\mathcal F(t)\), and \(\mathbb E[X(t)]=0\) for \(t\le T\).
2. (Itô isometry) \(\operatorname{Var}\Big(\int_0^T\alpha\,dW\Big)=\mathbb E\Big[\int_0^T\alpha^2(s)\,ds\Big]\).
3. (Quadratic variation) \([X,X]_t=\int_0^t\alpha^2(s)\,ds\) for \(t\le T\).
:::

:::note Quadratic variation and variance
The quadratic variation is a result that depends on the individual path, whereas the variance is the average of the quadratic variation over all paths. That is, 2 and 3 show

$$
\operatorname{Var}(X(t))=\mathbb E\big[[X,X]_t\big].
$$
:::
