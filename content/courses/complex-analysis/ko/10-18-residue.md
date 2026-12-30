:::def Definition 10.41 (meromorphic function)
다음을 만족하는 \(A\subset\Omega\)가 있으면 \(f\)를 \(\Omega\)에서 **meromorphic**이라 한다.

(i) \(f\in H(\Omega\setminus A)\),

(ii) \(A\)는 \(\Omega\) 안에 limit point가 없다,

(iii) \(f\)는 \(A\)의 각 점에서 pole을 갖는다.
:::

:::note Remark / Note
\(A=\emptyset\)도 허용되므로 모든 \(f\in H(\Omega)\)는 \(\Omega\)에서 meromorphic이다. (ii)에 의해 \(A\)는 at most countable이다.
:::

:::def Definition (principal part, residue)
\(f\)가 \(z_0\in A\)에서 pole을 가지고, \(Q\)를 \(z_0\)에서의 **principal part**라 하자. 즉 \(f-Q\)는 \(z_0\) 근처에서 holomorphic이다. \(Q\)는 다음 꼴이다.

$$
Q(z)=\sum_{k=1}^{m}\frac{c_k}{(z-z_0)^k}\qquad(c_m\ne0)\quad(\text{pole of order }m).
$$

\(c_1\)을 \(z_0\)에서 \(f\)의 **residue**라 한다: \(c_1=\operatorname{Res}(f;z_0)\).
:::

:::note Note: integrate하면 \(c_1\)만 남는다
\(\gamma\)를 \(z_0\) 근처의 "작은" closed path라 하자 (다른 pole들과 만나지 않는다). 그러면 \(\int_\gamma(f-Q)\,dz=0\)이므로

$$
\int_\gamma f\,dz=\int_\gamma Q\,dz=c_1\int_\gamma\frac{dz}{z-z_0}+\sum_{k=2}^{m}c_k\int_\gamma\frac{dz}{(z-z_0)^k}=c_1\,2\pi i\,\operatorname{Ind}_\gamma(z_0).
$$

\(k\ge2\)인 항은 Theorem 10.12의 corollary (closed \(\gamma\), \(n\ne-1\)에서 \(\int_\gamma z^n\,dz=0\))에 의해 사라진다.
:::

:::thm 10.42 The residue theorem
\(f\)가 \(\Omega\)에서 meromorphic, \(A\)가 \(f\)의 pole의 set, \(\Gamma\)가 \(\Omega^c\)에서 \(\operatorname{Ind}_\Gamma=0\)인 \(\Omega\setminus A\) 안의 cycle이라 하자 (안에 구멍이 없다). 그러면 \(\operatorname{Ind}_\Gamma(a)\ne0\)인 \(a\in A\)는 유한 개뿐이고

$$
\frac{1}{2\pi i}\int_\Gamma f(z)\,dz=\sum_{a\in A}\operatorname{Res}(f;a)\,\operatorname{Ind}_\Gamma(a).
$$
:::

:::ex Example
\(z_1,z_2\)가 \(f\)의 pole이면, 변형 theorem으로 바깥 path를 \(z_1\)과 \(z_2\)를 각각 감싸는 작은 circle들로 바꿀 수 있다. 겹쳐 지나가는 line 구간은 방향이 반대라서 서로 지워진다.
:::

:::proof \(B=\{a\in A:\operatorname{Ind}_\Gamma(a)\ne0\}\)는 finite
\(W=\mathbb C\setminus\Gamma^*\)라 하자. \(W\)의 unbounded component에서 \(\operatorname{Ind}_\Gamma=0\)이므로 \(B\)는 bounded이다. 다음을 생각하자.

$$
K=\Gamma^*\cup\{z\in W: \ \operatorname{Ind}_\Gamma(z)\ne0\}.
$$

\(\operatorname{Ind}_\Gamma\)는 \(W\)의 각 component에서 constant이므로 \(\{z\in W: \operatorname{Ind}_\Gamma(z)=0\}\)은 open이고, \(K\)는 closed, bounded, 즉 compact이다. \(\Omega^c\)에서 \(\operatorname{Ind}_\Gamma=0\)이고 \(\Gamma^*\subset\Omega\)이므로 \(K\subset\Omega\)이다. \(A\)는 \(\Omega\) 안에 limit point가 없으므로 \(B\subset A\cap K\)는 finite이다.
:::

:::fix 교정
노트는 \(B\)가 infinite set이면 limit point \(z_0\)가 있고 \(z_0\)를 포함하는 \(W\)의 component를 잡는다. limit point가 \(\Gamma^*\) 위에 있을 수 있고, \(z_0\)가 \(A\)에 속한다는 보장도 없다. 위처럼 \(\Omega\) 안의 compact set \(K\)를 쓰면 두 경우가 함께 처리된다.
:::

:::proof 유수 formula
\(B=\{a_1,\dots,a_N\}\) (서로 다름), \(Q_j\)를 \(a_j\)에서 \(f\)의 principal part라 하자. 그러면

$$
g=f-(Q_1+\dots+Q_N)
$$

는 (removable singularity를 없애면) \(\Omega\setminus(A\setminus B)\)에서 holomorphic이다. \(B\)의 pole로 생기는 singularity는 다 없앴다. \(\Omega^c\cup(A\setminus B)\)에서 \(\operatorname{Ind}_\Gamma=0\)이므로 Cauchy's theorem에 의해 \(\int_\Gamma g\,dz=0\), 즉

$$
\int_\Gamma f\,dz=\sum_{j=1}^{N}\int_\Gamma Q_j\,dz=2\pi i\sum_{j=1}^{N}\operatorname{Res}(f;a_j)\,\operatorname{Ind}_\Gamma(a_j)\quad(\text{by the Note}).\quad∎
$$
:::
