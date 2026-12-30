---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.19 The Argument Principle and Rouché's Theorem
---
:::thm Theorem 10.43
Suppose \(\gamma\) is a closed path in \(\Omega\) with \(\operatorname{Ind}_\gamma=0\) on \(\Omega^c\) and \(\operatorname{Ind}_\gamma=0\) or \(1\) on \(\Omega\setminus\gamma^*\) (simple closed: 한 바퀴만 돌거나 안 돈다). Let \(\Omega_1=\{\alpha\in\Omega:\operatorname{Ind}_\gamma(\alpha)=1\}\) (inside of \(\gamma\)). For \(f\) meromorphic in \(\Omega\), let

\(N_f\) = the number of zeros of \(f\) in \(\Omega_1\), \(P_f\) = the number of poles of \(f\) in \(\Omega_1\) (counted with multiplicity).

**(a) Argument principle.** If \(f\) has no zeros and no poles on \(\gamma^*\), then

$$
\frac{1}{2\pi i}\int_\gamma\frac{f'(z)}{f(z)}\,dz=N_f-P_f=\operatorname{Ind}_{f\circ\gamma}(0).
$$

**(b) Rouché's theorem.** If \(f,g\in H(\Omega)\) and \(|f-g|<|f|\) on \(\gamma^*\), then \(N_f=N_g\) (equivalently \(\operatorname{Ind}_{f\circ\gamma}(0)=\operatorname{Ind}_{g\circ\gamma}(0)\)).
:::

:::fix 교정
노트의 (b)는 \(g\in H(\Omega)\)만 적었다. \(f\)가 meromorphic이면 (a)가 주는 값은 \(N_f-P_f\)이므로, \(N_f=N_g\)라고 쓰려면 \(f\)도 holomorphic이어야 한다.
:::

:::proof (a) 유수 계산
Let \(a\) be a zero of \(f\) of multiplicity \(m\). Then \(f(z)=(z-a)^m g(z)\) with \(g\) holomorphic and zero free near \(a\), so

$$
\frac{f'(z)}{f(z)}=\frac{g'(z)}{g(z)}+\frac{m}{z-a}\quad\text{near }a,
$$

where \(g'/g\) is holomorphic near \(a\). Hence \(\operatorname{Res}(f'/f;a)=m\).

Similarly, if \(f\) has a pole of order \(k\) at \(b\), then \(f(z)=\dfrac{g(z)}{(z-b)^k}\) with \(g\) holomorphic and zero free near \(b\), so

$$
\frac{f'(z)}{f(z)}=\frac{g'(z)}{g(z)}+\frac{-k}{z-b},
$$

and \(\operatorname{Res}(f'/f;b)=-k\). By the residue theorem (\(\operatorname{Ind}_\gamma\) is \(1\) inside \(\gamma\) and \(0\) outside),

$$
\frac{1}{2\pi i}\int_\gamma\frac{f'}{f}\,dz=\sum_{a:\ \text{zero}}\operatorname{Res}\Big(\frac{f'}{f};a\Big)\operatorname{Ind}_\gamma(a)+\sum_{b:\ \text{pole}}\operatorname{Res}\Big(\frac{f'}{f};b\Big)\operatorname{Ind}_\gamma(b)=N_f-P_f .
$$
:::

:::proof (a) winding number와의 관계

$$
\operatorname{Ind}_{f\circ\gamma}(0)=\frac{1}{2\pi i}\int_{f\circ\gamma}\frac{dz}{z}=\frac{1}{2\pi i}\int_0^{1}\frac{f'(\gamma(t))\,\gamma'(t)}{f(\gamma(t))}\,dt=\frac{1}{2\pi i}\int_\gamma\frac{f'(z)}{f(z)}\,dz .
$$

The first equality is the definition of the index, the second the chain rule. ∎
:::

:::proof (b)
By (a), \(\operatorname{Ind}_{f\circ\gamma}(0)=N_f\) and \(\operatorname{Ind}_{g\circ\gamma}(0)=N_g\) (the inequality shows that neither \(f\) nor \(g\) vanishes on \(\gamma^*\)). By assumption, for all \(t\in[0,1]\),

$$
|g(\gamma(t))-f(\gamma(t))|<|0-f(\gamma(t))| ,
$$

so by Lemma 10.39, \(\operatorname{Ind}_{g\circ\gamma}(0)=\operatorname{Ind}_{f\circ\gamma}(0)\), i.e. \(N_g=N_f\). ∎
:::

:::ex Problem 10.44 (meaning)

$$
\lim_{A\to\infty}\int_{-A}^{A}\frac{\sin x}{x}\,e^{itx}\,dx=\begin{cases}\pi, & |t|<1,\\ 0, & |t|>1.\end{cases}
$$

Let \(f(x)=\dfrac{\sin x}{x}\). 위 식은 \(f\)의 Fourier transformation \(\hat f\)가 (정규화 constant을 빼면) \(\mathbf 1_{[-1,1]}\)이라는 뜻이고, \(\hat f\in L^1\)의 Fourier transformation이 다시 \(f\)가 된다.
:::

:::note Remark: principal value

$$
\lim_{A\to\infty}\int_{-A}^{A}(\cdots)=\text{(p.v.)}\int_{-\infty}^{\infty}(\cdots)
$$

integrand가 \(L^1\)이 아닌 경우에 이렇게 **principal value**로 읽는다. 각 \(\int_{-A}^{A}\)는 Lebesgue integral이고, 전체는 그 limit다(통상의 이상적분과 다르다).
:::
