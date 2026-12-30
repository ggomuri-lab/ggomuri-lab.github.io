:::def Riemann sphere

$$
S^2=\mathbb C\cup\{\infty\}.
$$

이 topology에서 \(S^2\)는 \(\mathbb R^3\)의 unit sphere와 homeomorphic이다.
:::

infinity의 punctured neighborhood는 \(\mathbb C\) 안의 (disc 바깥 모양의) bounded가 아닌 open set이다. \(D'(\infty;R)=\{z\in\mathbb C:|z|>R\}\).

:::def Isolated singularity at \(\infty\)
\(f\in H(D'(\infty;R))\)이면 \(f\)는 \(\infty\)에서 isolated singularity를 갖는다. 이것은

1. \(f(1/z)\)가 \(0\)에서 removable singularity를 가지면 **removable**이다 (\(f(1/z)\)는 \(0\)의 deleted neighborhood에서 holomorphic) \(\iff\lim_{z\to0}z\,f(1/z)=0\),
2. \(f(1/z)\)가 \(0\)에서 (order \(k\)의) pole을 가지면 (order \(k\)의) **pole**이다,
3. \(f(1/z)\)가 \(0\)에서 essential singularity를 가지면 **essential singularity**이다.
:::

:::fix 교정
노트의 1번에는 \(\lim_{z\to0}f(1/z)=0\)으로 적혀 있다. Riemann theorem의 조건은 \(\lim_{z\to0}z\,f(1/z)=0\)이다(constant function \(1\)도 \(\infty\)에서 제거 가능).
:::

:::note Note
- \(f\)가 \(\infty\)에서 removable singularity를 갖는다 \(\iff f\)가 \(\infty\)의 deleted neighborhood에서 bounded (Riemann) \(\iff\displaystyle\lim_{z\to\infty}\frac{f(z)}{z}=0\).
- 모든 nonconstant polynomial은 \(\infty\)에서 pole (order \(k\) = degree)을 갖는다: \(a_0+a_1z+\dots+a_kz^k\)에서 \(a_1z+\dots+a_kz^k\)가 principal part이다.
- polynomial이 아닌 모든 entire function은 \(\infty\)에서 essential singularity를 갖는다 (\(\infty\)에서 principal part가 무한히 많다).
:::

:::def Rational functions
\(Q,P\)가 polynomial이고 \(P\)가 nonconstant일 때 \(Q/P\)는 다음의 **partial fractions decomposition**을 갖는다.

$$
\frac{Q(z)}{P(z)}=A_0(z)+\sum_{j=1}^{k}A_j\Big(\frac{1}{z-a_j}\Big),
$$

여기서 \(A_0,\dots,A_k\)는 polynomial, \(A_1,\dots,A_k\)는 constant term이 없고, \(a_1,\dots,a_k\)는 \(P\)의 서로 다른 zero이다.
:::

:::fix 교정
노트는 \(\sum A_j/(z-a_j)\)라고 쓰고 \(a_j\)를 "\(Q\)의 zero"이라 했다. multiple root가 있으면 \(1/(z-a_j)\)의 polynomial이 필요하고, \(a_j\)는 denominator \(P\)의 zero다.
:::

:::thm Lemma 13.3
\(\Omega\)를 \(\mathbb C\)의 open set (connected일 필요 없음)이라 하자. 다음을 만족하는 \(\Omega\) 안의 compact set \(K_1,K_2,\dots\)가 있다.

(i) \(\Omega=\bigcup_{n=1}^\infty K_n\),

(ii) \(K_n\subset\operatorname{Int}(K_{n+1})\),

(iii) \(\Omega\)의 모든 compact subset은 어떤 \(K_n\)에 포함된다,

(iv) \(S^2\setminus K_n\)의 모든 component는 \(S^2\setminus\Omega\)의 component를 하나 포함한다.
:::

:::proof sketch
(**spherical metric**, spherical metric의 distance로) 다음과 같이 두자.

$$
K_n=\{z\in\Omega:\operatorname{dist}(z,S^2\setminus\Omega)\ge\tfrac1n\}=\Big(\bigcup_{a\in S^2\setminus\Omega}(\tfrac1n\text{-neighborhood of }a)\Big)^c .
$$

직관적으로 (iv)는 "\(K_n\) 안에 (\(\Omega\)에 없던) 구멍이 생기지 않는다"는 뜻이다. 그런 구멍이 있다면 그 구멍은 \(S^2\setminus\Omega\)의 component를 품지 못한다.
:::

:::fix 교정
노트의 정의는 \(\operatorname{dist}(z,\partial\Omega)<1/n\)으로 되어 있다. boundary에서 \(1/n\) **이상** 떨어진 점을 모아야 \(K_n\)이 compact이고 커진다. 바로 다음 줄의 complement 표현이 그 뜻이다.
:::
