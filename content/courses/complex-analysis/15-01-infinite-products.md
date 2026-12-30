---
chapter: Chapter 15. Zeros of Holomorphic Functions
title: 15.1 Infinite Products
---
:::def Infinite product
For \(\{u_n\}\subset\mathbb C\) let \(p_n=(1+u_1)\cdots(1+u_n)\) (partial product). We write \(\prod_{n=1}^\infty(1+u_n)=p\) iff \(\lim_{n\to\infty}p_n=p\).
:::

:::note Note
If \(p\ne0\), then \(\dfrac{p_{n+1}}{p_n}=1+u_{n+1}\to1\), so \(u_n\to0\).
:::

:::thm Lemma 15.3
Let \(p_N=\prod_{n=1}^N(1+u_n)\) and \(p_N^*=\prod_{n=1}^N(1+|u_n|)\). Then

$$
|p_N-1|\le p_N^*-1,\qquad p_N^*\le e^{|u_1|+\dots+|u_N|}.
$$
:::

:::proof
Since \(1+x\le e^x\), \(p_N^*\le e^{\sum_1^N|u_n|}\). Also \(p_N-1\) is a polynomial in \(u_1,\dots,u_N\) with nonnegative coefficients and no constant term, so by the triangle inequality \(|p_N-1|\) is at most the same polynomial in \(|u_1|,\dots,|u_N|\), which is \(p_N^*-1\). ∎
:::

:::thm Theorem 15.4
Let \(\{u_n\}\) be bounded complex functions on a set \(S\) such that \(\sum|u_n|\) converges uniformly on \(S\). Then

(1) \(f(s)=\prod_{n=1}^\infty(1+u_n(s))\) converges uniformly on \(S\),

(2) \(f(s_0)=0\) at some \(s_0\in S\) iff \(u_n(s_0)=-1\) for some \(n\),

(3) the order of the factors can be rearranged arbitrarily.

(조금씩 작아지면서 곱이 \(0\)으로 가는 상황은 생기지 않는다.)
:::

:::proof (1), (3)
Let \(p_N=\prod_{n=1}^N(1+u_n(s))\). There is \(C_1\) with \(\sum|u_n|\le C_1\) on \(S\), so by the lemma \(|p_N|\le e^{C_1}=:C\).

Let \(\varepsilon\in(0,\tfrac12)\) and choose \(N_0\) with \(\sum_{n=N_0}^\infty|u_n(s)|<\varepsilon\) for all \(s\in S\) (uniform convergence). Let \(\{n_1,n_2,\dots\}\) be any rearrangement of \(\{1,2,\dots\}\), let \(N\ge N_0\), and take \(M\) so large that \(\{1,\dots,N\}\subset\{n_1,\dots,n_M\}\). Put \(E_M=\{n_1,\dots,n_M\}\setminus\{1,\dots,N\}\) and \(q_M=\prod_{k=1}^M(1+u_{n_k})\). Then

$$
q_M=p_N\prod_{n_k\in E_M}(1+u_{n_k}),
$$

$$
|q_M-p_N|\le|p_N|\,\Big(\prod_{n_k\in E_M}(1+|u_{n_k}|)-1\Big)\le C\big(e^{\sum_{E_M}|u_{n_k}|}-1\big)\le C(e^\varepsilon-1).
$$

With \(n_k=k\) we have \(q_M=p_M\), so for \(M,N\ge N_0\),

$$
|p_M-p_N|\le C(e^\varepsilon-1)\le2C\varepsilon\qquad(\because e^x\le1+2x,\ 0\le x\le\tfrac12\le\ln2).
$$

So \(\{p_N\}\) is uniformly Cauchy, hence uniformly convergent on \(S\). For a rearrangement, \(|q_M-q_{M'}|\le|q_M-p_N|+|q_{M'}-p_N|\), and \(\{q_M\}\) converges uniformly to the same limit.
:::

:::proof (2)
From the estimate with \(N=N_0\),

$$
|p_M-p_{N_0}|\le|p_{N_0}|(e^\varepsilon-1)\le2|p_{N_0}|\varepsilon,
$$

so \(|p_M|\ge(1-2\varepsilon)|p_{N_0}|\) with \(1-2\varepsilon>0\). Letting \(M\to\infty\), \(|f|\ge(1-2\varepsilon)|p_{N_0}|\). So \(f(s_0)=0\Rightarrow p_{N_0}(s_0)=0\), and conversely \(p_{N_0}(s_0)=0\Rightarrow f(s_0)=0\) (곱이므로). Hence \(f(s_0)=0\iff1+u_n(s_0)=0\) for some \(n\le N_0\). ∎
:::

:::thm Theorem 15.6
Let \(f_n\in H(\Omega)\) (\(\Omega\) a region), \(f_n\not\equiv0\), and suppose \(\sum_{n=1}^\infty|1-f_n|\) converges u.o.c.s. of \(\Omega\). Then

(1) \(f=\prod_{n=1}^\infty f_n\) converges u.o.c.s. of \(\Omega\) (so \(f\in H(\Omega)\)),

(2) \(m(f;z)=\sum_{n=1}^\infty m(f_n;z)\) for all \(z\in\Omega\),

where \(m(g;z)\) is the multiplicity of the zero of \(g\) at \(z\) (\(g\)가 \(z\)에서 \(0\)이 아니면 \(0\)).
:::

:::note
\(\sum m(f_n;z)\)는 모든 \(z\)에서 finite sum이어야 한다. \(z\)에서 \(0\)이 되는 \(f_n\)이 무한히 많으면 위 series가 diverge한다.
:::

:::proof
(1) Let \(u_n=f_n-1\) and apply Theorem 15.4 on compact sets.

(2) Fix \(z\in\Omega\). There is a neighborhood \(V\) of \(z\) and \(N\) such that \(\sum_{n=N}^\infty|1-f_n(w)|<\tfrac12\) on \(V\) \((\ast)\), so \(f_n(w)\ne0\) for \(n\ge N\): only finitely many \(f_n\) have a zero in \(V\). Write

$$
f=\Big(\prod_{n=1}^{N}f_n\Big)\Big(\prod_{n=N+1}^{\infty}f_n\Big),
$$

where the second factor is nonvanishing on \(V\) by \((\ast)\) and 15.4 (2). Therefore

$$
m(f;z)=\sum_{n=1}^{N}m(f_n;z)=\sum_{n=1}^{\infty}m(f_n;z).\quad∎
$$
:::
