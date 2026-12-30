:::def Definition (zero set)
\(f\in H(\Omega)\)에 대해 \(Z(f)=\{z\in\Omega:\ f(z)=0\}\)이다.
:::

:::thm Theorem 10.18
\(\Omega\)가 region이고 \(f\in H(\Omega)\)라 하자.

(1) \(Z(f)\)가 \(\Omega\) 안에 limit point를 가지면 \(Z(f)=\Omega\)이다.

(2) \(Z(f)\)가 \(\Omega\) 안에 limit point를 갖지 않으면, 모든 \(a\in Z(f)\)에 대해 \(m=m(a)\ge1\) (**multiplicity**)이 있어 \(g(a)\ne0\)인 어떤 \(g\in H(\Omega)\)로 \(f(z)=(z-a)^m g(z)\)이다.
:::

:::fix 교정
노트에는 \(m\ge0\), \(f(z)=f(a)+(z-a)^mg(z)\)로 적혀 있다. \(a\in Z(f)\)이므로 \(f(a)=0\)이고 \(m\ge1\)이다.
:::

:::proof \(A\) = \(Z(f)\)의 limit point 전체는 open이고 closed
\(A\)를 \(\Omega\) 안에 있는 \(Z(f)\)의 limit point 전체라 하자. \(f\)가 continuous이고 \(\{0\}\)이 closed이므로 \(Z(f)\)는 \(\Omega\)에서 closed이고, 따라서 \(A\subset Z(f)\)이다. Claim: \(A\)는 open이기도 하다 (그러면 connectedness에 의해 \(A=\emptyset\) 또는 \(A=\Omega\)).

\(a\in Z(f)\)를 잡고 \(D(a;r)\subset\Omega\)인 \(r>0\)를 택해 다음과 같이 쓴다.

$$
f(z)=\sum_{n=1}^{\infty}c_n(z-a)^n,\qquad z\in D(a;r)\quad(c_0=f(a)=0).
$$

\(D(a;r)\)에서 \(f\not\equiv0\)이라 하자. 그러면 \(c_m\ne0\)인 가장 작은 양의 정수 \(m\)이 있다.

$$
f(z)=\sum_{n=m}^{\infty}c_n(z-a)^n=(z-a)^m\sum_{n=m}^{\infty}c_n(z-a)^{n-m}=(z-a)^m\sum_{k=0}^{\infty}c_{k+m}(z-a)^k .
$$

\(g(z)=\sum_{k=0}^{\infty}c_{k+m}(z-a)^k\)라 두면 \(g\)는 \(a\) 근처에서 holomorphic이고 \(g(a)=c_m\ne0\)이다. \(g\)의 continuity에 의해 \(g\ne0\)인 \(a\) center의 disc가 있으므로 \(a\)는 \(Z(f)\)의 isolated point다.

contrapositive: \(a\)가 \(Z(f)\)의 limit point면 \(a\)의 neighborhood에서 \(f\equiv0\)이다. 따라서 \(a\)는 \(A\)의 interior point고 \(A\)는 open이다.
:::

:::proof (1)과 (2)
(1) \(A\ne\emptyset\)이다. \(B=\Omega\setminus A\)라 하자. \(A\)는 closed (\(Z(f)\)의 limit point 전체)이므로 \(B\)는 open이고, \(\Omega=A\cup B\)는 open set의 disjoint union이다. \(\Omega\)가 connected이고 \(A\ne\emptyset\)이므로 \(A=\Omega\)이다.

(2) 다음을 정의한다.

$$
g(z)=\begin{cases}(z-a)^{-m}f(z), & z\in\Omega\setminus\{a\},\\ c_m, & z=a.\end{cases}
$$

그러면 \(g\in H(\Omega)\)이고 \(f(z)=(z-a)^m g(z)\)이다. ∎
:::

:::thm Corollary
\(f\in H(\Omega)\) (\(\Omega\)는 region)이고 \(f\not\equiv0\)이면 \(Z(f)\)는 at most countable (finite 또는 countable)이다.
:::

:::proof
\(Z(f)\) uncountable이면 \(\Omega\) 안에 limit point가 생긴다(Bolzano–Weierstrass).
:::

:::note 보충
\(\Omega\)는 compact set의 countable union이다. 각 compact set에 zero가 무한히 많으면 그 안에 limit point가 있으므로, limit point가 없으면 zero는 countable 개다.
:::

:::thm Corollary (Identity theorem)
\(\Omega\)가 region, \(f,g\in H(\Omega)\)이고 \(\Omega\) 안에서 \(z_n\to z_0\), \(z_n\ne z_0\)라 하자.

(1) 모든 \(n\in\mathbb N\)에서 \(f(z_n)=0\)이면 \(f\equiv0\)이다.

(2) 모든 \(n\in\mathbb N\)에서 \(f(z_n)=g(z_n)\)이면 \(f\equiv g\)이다.
:::

:::fix 교정
노트에는 \(z_n\ne z_0\) 조건이 없다. 이 조건이 없으면 \(z_n=z_0\)인 constant sequence로도 가정이 성립해 theorem이 거짓이 된다.
:::

:::proof
(1) \(z_0\)는 \(Z(f)\)의 limit point므로 10.18에 의해 \(Z(f)=\Omega\), 즉 \(f\equiv0\)이다.

(2) \(h=f-g\)라 두자. 그러면 \(z_0\)는 \(Z(h)\)의 limit point므로 (1)에 의해 \(h\equiv0\)이다. 따라서 \(f\equiv g\)이다. ∎
:::

:::note \(\Omega\)가 connected가 아니면 theorem이 성립하지 않는다
\(\Omega=\Omega_0\cup\Omega_1\) (\(\Omega_0,\Omega_1\)은 disjoint open set)이면

$$
f(z)=\begin{cases}0, & z\in\Omega_0,\\ 1, & z\in\Omega_1.\end{cases}
$$

라 두자. 그러면 \(f\)는 \(\Omega_0\)에서 \(0\)이지만 \(f\not\equiv0\)이다.
:::
