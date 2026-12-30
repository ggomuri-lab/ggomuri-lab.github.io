\((\Omega,\mathcal F,\mathbb P)\)를 probability space, \(X: \Omega\to\mathbb R\)를 random variable이라 하자. \(X\)가 생성하는 \(\sigma\)-algebra는 다음과 같다.

$$
\sigma(X):=\{X^{-1}(B):B\in\mathcal B(\mathbb R)\}.
$$

:::def 2.1.1 Filtration
\(\Omega\) 위의 \(\sigma\)-algebra들의 모임 \(\{\mathcal F_t\}_t\)가 모든 \(s\le t\)에서 \(\mathcal F_s\subset\mathcal F_t\)이면 **filtration**이라 한다. 즉 filtration은 증가하는 \(\sigma\)-algebra의 모임이다.
:::

:::thm Functions measurable with respect to σ(X)
\(X\)를 \((\Omega,\mathcal F,\mathbb P)\) 위의 random variable이라 하자. \(Y\)가 \(\sigma(X)\)-measurable이면 \(Y=f(X)\)인 Borel measurable \(f\)가 있다.
:::

:::proof
**Step 1.** \(Y=\mathbf 1_A\), \(A\in\sigma(X)\)라 하자. \(A=X^{-1}(B)\)인 \(B\in\mathcal B(\mathbb R)\)가 있으므로

$$
Y(\omega)=\mathbf 1_{X^{-1}(B)}(\omega)=\mathbf 1_B(X(\omega)).
$$

따라서 \(f=\mathbf 1_B\)로 잡으면 된다.

**Step 2.** simple function은 indicator function의 유한 linear combination이므로 simple \(Y\)에 대해서도 성립한다.

**Step 3.** \(Y\ge0\)라 하자. simple approximation theorem에 의해 \(0\le Y_n\uparrow Y\)인 simple \(\sigma(X)\)-measurable \(Y_n\)이 있고, Step 2에 의해 \(Y_n=f_n(X)\)이다. 다음과 같이 두자.

$$
A=\{t\in\mathbb R: \ \{f_n(t)\}\text{ converges to a finite limit}\}.
$$

\(f_n\)이 Borel이므로 \(A\in\mathcal B(\mathbb R)\)이고 \(f:=\lim_{n\to\infty}f_n\mathbf 1_A\)는 Borel이다. \(f_n(X(\omega))=Y_n(\omega)\to Y(\omega)\)이므로 \(X(\omega)\in A\)이고 \(Y=f(X)\)이다.

**Step 4.** 일반적인 \(Y\)는 \(Y^+\)와 \(Y^-\)에 Step 3을 적용한다. ∎
:::

:::fix 교정
노트는 \(Y\ge0\)인 경우(Step 3)에서 증명을 끝냈다. 일반적인 \(Y\)는 \(Y^+-Y^-\)로 나누어야 하므로 Step 4를 덧붙였다.
:::

:::def Several random variables
random variable \(X_1,\dots,X_M\)에 대해

$$
\mathcal G=\sigma(X_1,\dots,X_M):=\sigma\Big(\bigcup_{i=1}^{M}\{\{X_i\in B\}:B\in\mathcal B(\mathbb R)\}\Big).
$$
:::

:::fix 교정
노트는 \(\sigma(X_1,\dots,X_M)\)을 \(\{X_i\in B\}\)들의 합집합 자체로 적었다. 합집합은 보통 \(\sigma\)-algebra가 아니므로, 그것이 **생성하는** \(\sigma\)-algebra여야 한다.
:::

:::thm 2.1.15
\(Y\)가 \(\sigma(X_1,\dots,X_M)\)-measurable이면 \(Y=h(X_1,\dots,X_M)\)인 Borel function \(h\)가 있다.
:::

:::note Market movements
\(\xi(t_i)(\omega):=\omega_i\)를 기간 \(i\)에서의 시장의 움직임이라 하자. \(Y\)가 \(\sigma(\xi(t_1),\dots,\xi(t_k))\)-measurable이면 다음을 만족하는 Borel function \(h\)가 있다.

$$
Y(\omega)=h\big(\xi(t_1)(\omega),\dots,\xi(t_k)(\omega)\big)=h(\omega_1,\dots,\omega_k).
$$

즉 \(Y(\omega)\)의 값은 \((\omega_1,\dots,\omega_k)\)에만 의존한다. \(\mathcal F(t_k):=\sigma(\xi(t_1),\dots,\xi(t_k))\)라 하자. 각 \(k\)에서 \(X(t_k)\)가 \(\mathcal F(t_k)\)-measurable이면 \(\{X(t_k)\}\)는 \(\mathcal F(t_k)\)에 adapted라고 한다.
:::

:::def 2.1.16 Adapted
모든 \(t>0\)에서 \(X(t)\)가 \(\mathcal F(t)\)-measurable이면 \(X(t)\)는 filtration \(\mathcal F(t)\)에 대해 **adapted**이다.
:::

:::def 2.1.17 Predictable
\(\{X_k:k\ge0\}\)를 discrete random process라 하자. \(X_0\)가 \(\mathcal F_0\)-measurable이고 \(X_{k+1}\)이 \(\mathcal F_k\)-measurable이면 \(X_k\)는 filtration \(\mathcal F_k\)에 대해 **predictable**이다.
:::
