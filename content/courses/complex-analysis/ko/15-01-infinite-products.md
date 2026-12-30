:::def Infinite product
\(\{u_n\}\subset\mathbb C\)에 대해 \(p_n=(1+u_1)\cdots(1+u_n)\) (partial product)이라 하자. \(\lim_{n\to\infty}p_n=p\)이면 \(\prod_{n=1}^\infty(1+u_n)=p\)로 쓴다.
:::

:::note Note
\(p\ne0\)이면 \(\dfrac{p_{n+1}}{p_n}=1+u_{n+1}\to1\)이므로 \(u_n\to0\)이다.
:::

:::thm Lemma 15.3
\(p_N=\prod_{n=1}^N(1+u_n)\), \(p_N^*=\prod_{n=1}^N(1+|u_n|)\)라 하자. 그러면

$$
|p_N-1|\le p_N^*-1,\qquad p_N^*\le e^{|u_1|+\dots+|u_N|}.
$$
:::

:::proof
\(1+x\le e^x\)이므로 \(p_N^*\le e^{\sum_1^N|u_n|}\)이다. 또 \(p_N-1\)은 coefficient가 음이 아니고 constant term이 없는 \(u_1,\dots,u_N\)의 polynomial이므로, triangle inequality에 의해 \(|p_N-1|\)은 \(|u_1|,\dots,|u_N|\)의 같은 polynomial, 즉 \(p_N^*-1\) 이하이다. ∎
:::

:::thm Theorem 15.4
\(\{u_n\}\)을 set \(S\) 위의 bounded complex function이라 하고 \(\sum|u_n|\)이 \(S\)에서 uniformly converge한다고 하자. 그러면

(1) \(f(s)=\prod_{n=1}^\infty(1+u_n(s))\)는 \(S\)에서 uniformly converge한다,

(2) 어떤 \(s_0\in S\)에서 \(f(s_0)=0\) iff 어떤 \(n\)에서 \(u_n(s_0)=-1\),

(3) factor의 순서는 임의로 바꿀 수 있다.

(조금씩 작아지면서 곱이 \(0\)으로 가는 상황은 생기지 않는다.)
:::

:::proof (1), (3)
\(p_N=\prod_{n=1}^N(1+u_n(s))\)라 하자. \(S\)에서 \(\sum|u_n|\le C_1\)인 \(C_1\)이 있으므로 lemma에 의해 \(|p_N|\le e^{C_1}=:C\)이다.

\(\varepsilon\in(0,\tfrac12)\)라 하고 모든 \(s\in S\)에서 \(\sum_{n=N_0}^\infty|u_n(s)|<\varepsilon\)인 \(N_0\)를 택한다 (uniform convergence). \(\{n_1,n_2,\dots\}\)를 \(\{1,2,\dots\}\)의 임의의 rearrangement라 하고, \(N\ge N_0\), \(\{1,\dots,N\}\subset\{n_1,\dots,n_M\}\)이 되도록 \(M\)을 크게 잡는다. \(E_M=\{n_1,\dots,n_M\}\setminus\{1,\dots,N\}\), \(q_M=\prod_{k=1}^M(1+u_{n_k})\)라 두면

$$
q_M=p_N\prod_{n_k\in E_M}(1+u_{n_k}),
$$

$$
|q_M-p_N|\le|p_N|\,\Big(\prod_{n_k\in E_M}(1+|u_{n_k}|)-1\Big)\le C\big(e^{\sum_{E_M}|u_{n_k}|}-1\big)\le C(e^\varepsilon-1).
$$

\(n_k=k\)이면 \(q_M=p_M\)이므로 \(M,N\ge N_0\)에서

$$
|p_M-p_N|\le C(e^\varepsilon-1)\le2C\varepsilon\qquad(\because e^x\le1+2x,\ 0\le x\le\tfrac12\le\ln2).
$$

따라서 \(\{p_N\}\)은 uniformly Cauchy이고 \(S\)에서 uniformly converge한다. rearrangement에 대해서는 \(|q_M-q_{M'}|\le|q_M-p_N|+|q_{M'}-p_N|\)이고 \(\{q_M\}\)은 같은 limit로 uniformly converge한다.
:::

:::proof (2)
\(N=N_0\)인 평가에서

$$
|p_M-p_{N_0}|\le|p_{N_0}|(e^\varepsilon-1)\le2|p_{N_0}|\varepsilon,
$$

이므로 \(1-2\varepsilon>0\)에 대해 \(|p_M|\ge(1-2\varepsilon)|p_{N_0}|\)이다. \(M\to\infty\)이면 \(|f|\ge(1-2\varepsilon)|p_{N_0}|\)이다. 따라서 \(f(s_0)=0\Rightarrow p_{N_0}(s_0)=0\)이고, 반대로 \(p_{N_0}(s_0)=0\Rightarrow f(s_0)=0\) (곱이므로). 그러므로 \(f(s_0)=0\iff\) 어떤 \(n\le N_0\)에서 \(1+u_n(s_0)=0\)이다. ∎
:::

:::thm Theorem 15.6
\(f_n\in H(\Omega)\) (\(\Omega\)는 region), \(f_n\not\equiv0\)이고 \(\sum_{n=1}^\infty|1-f_n|\)이 \(\Omega\)에서 u.o.c.s. converge한다고 하자. 그러면

(1) \(f=\prod_{n=1}^\infty f_n\)은 \(\Omega\)에서 u.o.c.s. converge한다 (따라서 \(f\in H(\Omega)\)),

(2) 모든 \(z\in\Omega\)에서 \(m(f;z)=\sum_{n=1}^\infty m(f_n;z)\),

여기서 \(m(g;z)\)는 \(z\)에서 \(g\)의 zero의 multiplicity이다 (\(g\)가 \(z\)에서 \(0\)이 아니면 \(0\)).
:::

:::note
\(\sum m(f_n;z)\)는 모든 \(z\)에서 finite sum이어야 한다. \(z\)에서 \(0\)이 되는 \(f_n\)이 무한히 많으면 위 series가 diverge한다.
:::

:::proof
(1) \(u_n=f_n-1\)로 두고 compact set에서 Theorem 15.4를 적용한다.

(2) \(z\in\Omega\)를 고정한다. \(V\)에서 \(\sum_{n=N}^\infty|1-f_n(w)|<\tfrac12\) \((\ast)\)인 \(z\)의 neighborhood \(V\)와 \(N\)이 있으므로 \(n\ge N\)에서 \(f_n(w)\ne0\)이다. 즉 유한 개의 \(f_n\)만 \(V\)에서 zero를 갖는다.

$$
f=\Big(\prod_{n=1}^{N}f_n\Big)\Big(\prod_{n=N+1}^{\infty}f_n\Big),
$$

로 쓰면 둘째 factor는 \((\ast)\)와 15.4 (2)에 의해 \(V\)에서 사라지지 않는다. 따라서

$$
m(f;z)=\sum_{n=1}^{N}m(f_n;z)=\sum_{n=1}^{\infty}m(f_n;z).\quad∎
$$
:::
