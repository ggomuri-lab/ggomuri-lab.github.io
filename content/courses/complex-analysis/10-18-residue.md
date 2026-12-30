---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.18 Meromorphic Functions and the Residue Theorem
---
:::def Definition 10.41 (meromorphic function)
\(f\) is said to be **meromorphic** on \(\Omega\) if there is \(A\subset\Omega\) such that

(i) \(f\in H(\Omega\setminus A)\),

(ii) \(A\) has no limit point in \(\Omega\),

(iii) \(f\) has a pole at each point of \(A\).
:::

:::note Remark / Note
\(A=\emptyset\) is allowed, so every \(f\in H(\Omega)\) is meromorphic on \(\Omega\). By (ii), \(A\) is at most countable.
:::

:::def Definition (principal part, residue)
Suppose \(f\) has a pole at \(z_0\in A\), and let \(Q\) be the **principal part** at \(z_0\), so that \(f-Q\) is holomorphic near \(z_0\). \(Q\) is of the form

$$
Q(z)=\sum_{k=1}^{m}\frac{c_k}{(z-z_0)^k}\qquad(c_m\ne0)\quad(\text{pole of order }m).
$$

\(c_1\) is the **residue** of \(f\) at \(z_0\): \(c_1=\operatorname{Res}(f;z_0)\).
:::

:::note Note: integrate하면 \(c_1\)만 남는다
Let \(\gamma\) be a "small" closed path near \(z_0\) (다른 pole들과 만나지 않는다). Then \(\int_\gamma(f-Q)\,dz=0\), so

$$
\int_\gamma f\,dz=\int_\gamma Q\,dz=c_1\int_\gamma\frac{dz}{z-z_0}+\sum_{k=2}^{m}c_k\int_\gamma\frac{dz}{(z-z_0)^k}=c_1\,2\pi i\,\operatorname{Ind}_\gamma(z_0).
$$

The terms with \(k\ge2\) vanish by the corollary of Theorem 10.12 (\(\int_\gamma z^n\,dz=0\) for closed \(\gamma\), \(n\ne-1\)).
:::

:::thm 10.42 The residue theorem
Suppose \(f\) is meromorphic in \(\Omega\), \(A\) is the set of poles of \(f\), and \(\Gamma\) is a cycle in \(\Omega\setminus A\) with \(\operatorname{Ind}_\Gamma=0\) on \(\Omega^c\) (no hole inside). Then \(\operatorname{Ind}_\Gamma(a)\ne0\) for only finitely many \(a\in A\), and

$$
\frac{1}{2\pi i}\int_\Gamma f(z)\,dz=\sum_{a\in A}\operatorname{Res}(f;a)\,\operatorname{Ind}_\Gamma(a).
$$
:::

:::ex Example
\(z_1,z_2\)가 \(f\)의 pole이면, 변형 theorem으로 바깥 path를 \(z_1\)과 \(z_2\)를 각각 감싸는 작은 circle들로 바꿀 수 있다. 겹쳐 지나가는 line 구간은 방향이 반대라서 서로 지워진다.
:::

:::proof \(B=\{a\in A:\operatorname{Ind}_\Gamma(a)\ne0\}\) is finite
Let \(W=\mathbb C\setminus\Gamma^*\). Since \(\operatorname{Ind}_\Gamma=0\) on the unbounded component of \(W\), the set \(B\) is bounded. Consider

$$
K=\Gamma^*\cup\{z\in W: \ \operatorname{Ind}_\Gamma(z)\ne0\}.
$$

\(\operatorname{Ind}_\Gamma\) is constant on each component of \(W\), so \(\{z\in W: \operatorname{Ind}_\Gamma(z)=0\}\) is open and \(K\) is closed and bounded, hence compact. Since \(\operatorname{Ind}_\Gamma=0\) on \(\Omega^c\) and \(\Gamma^*\subset\Omega\), \(K\subset\Omega\). \(A\) has no limit point in \(\Omega\), so \(B\subset A\cap K\) is finite.
:::

:::fix 교정
노트는 \(B\)가 infinite set이면 limit point \(z_0\)가 있고 \(z_0\)를 포함하는 \(W\)의 component를 잡는다. limit point가 \(\Gamma^*\) 위에 있을 수 있고, \(z_0\)가 \(A\)에 속한다는 보장도 없다. 위처럼 \(\Omega\) 안의 compact set \(K\)를 쓰면 두 경우가 함께 처리된다.
:::

:::proof 유수 formula
Let \(B=\{a_1,\dots,a_N\}\) (distinct) and \(Q_j\) the principal part of \(f\) at \(a_j\). Then

$$
g=f-(Q_1+\dots+Q_N)
$$

is holomorphic (after removing the removable singularities) in \(\Omega\setminus(A\setminus B)\): \(B\)의 pole로 생기는 singularity는 다 없앴다. \(\operatorname{Ind}_\Gamma=0\) on \(\Omega^c\cup(A\setminus B)\), so by Cauchy's theorem \(\int_\Gamma g\,dz=0\), i.e.

$$
\int_\Gamma f\,dz=\sum_{j=1}^{N}\int_\Gamma Q_j\,dz=2\pi i\sum_{j=1}^{N}\operatorname{Res}(f;a_j)\,\operatorname{Ind}_\Gamma(a_j)\quad(\text{by the Note}).\quad∎
$$
:::
