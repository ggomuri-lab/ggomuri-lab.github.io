---
chapter: Chapter 11. Harmonic Functions
title: 11.7 Converse of the Mean Value Property
---
:::thm Theorem 11.13 (converse of the mean value property)
Suppose \(u\in C(\Omega)\), and for every \(a\in\Omega\) there is a sequence \(r_n=r_n(a)>0\), \(r_n\to0\), with \(\bar D(a;r_n)\subset\Omega\) and

$$
u(a)=\int_{-\pi}^{\pi}u(a+r_ne^{i\theta})\,\frac{d\theta}{2\pi}.
$$

Then \(u\in h(\Omega)\).
:::

:::fix 교정
노트에는 \(r_n\to0\) 조건이 적혀 있지 않다. 증명에서 "충분히 큰 \(n\)"에 대해 작은 circle이 unit disc 안에 들어가야 하므로 필요하다.
:::

:::proof
Fix \(\bar D(z_0;R)\subset\Omega\). WLOG \(z_0=0\), \(R=1\), and \(u\) real. Let

$$
v=P[u^*]\in h(\mathbb D),\qquad u^*=u|_{\mathbb T},\qquad g=u-v .
$$

By Theorem 11.8, \(g\) is real and continuous on \(\bar{\mathbb D}\) with \(g=0\) on \(\mathbb T\).

Suppose \(g>0\) at some point of \(\mathbb D\). Let \(E=\{z\in\bar{\mathbb D}:\ g \text{ has its max at } z\}\). \(E\) is closed and bounded, and \(E\subset\mathbb D\) since \(g=0\) on \(\mathbb T\); so \(E\) is compact in \(\mathbb D\). Choose \(a\in E\) with \(|a|\) maximal (최대 반경), so \(|z|\le|a|<1\) for all \(z\in E\).

For large \(n\), by the mean value property of \(u\) (assumed) and of \(v\) (harmonic),

$$
\int_{-\pi}^{\pi}g(a+r_ne^{it})\,\frac{dt}{2\pi}=g(a)
\quad\Longrightarrow\quad
\int_{-\pi}^{\pi}\big[g(a)-g(a+r_ne^{it})\big]\frac{dt}{2\pi}=0 .
$$

The integrand is continuous and \(\ge0\) (\(a\) is a max point of \(g\)), so \(g(a+r_ne^{it})=g(a)\) for all \(t\). Hence \(a+r_ne^{it}\in E\) for all \(t\). But for some \(t\), \(|a+r_ne^{it}|>|a|\): contradiction.

Therefore \(g\le0\) on \(\mathbb D\). Similarly \(g\ge0\). So \(g=0\), \(u=v\) on \(\mathbb D\), and \(u\) is harmonic on \(\mathbb D\). ∎
:::
