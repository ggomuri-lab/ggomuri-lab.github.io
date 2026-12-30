---
chapter: Chapter 10. Elementary Properties of Holomorphic Functions
title: 10.17 Homotopy and the Deformation Theorem
---
:::note 보충: homotopy의 정의
\(\Omega\) 안의 두 closed path \(\gamma_1,\gamma_2:[0,1]\to\Omega\)가 **homotopic** (\(\gamma_1\sim\gamma_2\))이라는 것은 continuous function \(H:[0,1]\times[0,1]\to\Omega\)가 있어서

$$
H(s,0)=\gamma_1(s),\qquad H(s,1)=\gamma_2(s),\qquad H(0,t)=H(1,t)
$$

를 만족한다는 뜻이다. (필기에는 정의가 따로 없고 아래 증명에서 이 세 조건을 쓴다.)
:::

:::thm Lemma 10.39
Let \(\gamma_1,\gamma_2\) be closed paths (on \([0,1]\)) and \(\alpha\in\mathbb C\). If

$$
|\gamma_2(s)-\gamma_1(s)|<|\alpha-\gamma_1(s)|\qquad\forall s\in[0,1],
$$

then \(\operatorname{Ind}_{\gamma_1}(\alpha)=\operatorname{Ind}_{\gamma_2}(\alpha)\).
:::

:::note 그림으로 보면
\(\alpha\)는 나무, \(\gamma_1\)은 사람, \(\gamma_2\)는 강아지다. 사람과 나무 사이의 distance가 사람과 강아지 사이의 distance보다 (strictly) 크면, 사람이 한 바퀴 돌 때 강아지도 나무에 부딪히거나 꼬이지 않고 같은 횟수를 돈다.
:::

:::proof
Let \(\gamma=\dfrac{\gamma_2-\alpha}{\gamma_1-\alpha}\). Then

$$
\frac{\gamma'}{\gamma}=\frac{\gamma_2'(\gamma_1-\alpha)-\gamma_1'(\gamma_2-\alpha)}{(\gamma_1-\alpha)(\gamma_2-\alpha)}=\frac{\gamma_2'}{\gamma_2-\alpha}-\frac{\gamma_1'}{\gamma_1-\alpha},
$$

and

$$
|\gamma-1|=\Big|\frac{\gamma_2-\gamma_1}{\gamma_1-\alpha}\Big|<\frac{|\gamma_1-\alpha|}{|\gamma_1-\alpha|}=1 .
$$

So \(\gamma^*\subset D(1;1)\), and \(1/z\) is holomorphic there. By Cauchy's theorem,

$$
2\pi i\,\operatorname{Ind}_\gamma(0)=\int_\gamma\frac{dz}{z}=\int_0^1\frac{\gamma'}{\gamma}\,ds=0 .
$$

Therefore

$$
\operatorname{Ind}_{\gamma_2}(\alpha)-\operatorname{Ind}_{\gamma_1}(\alpha)=\frac{1}{2\pi i}\int_0^1\Big(\frac{\gamma_2'}{\gamma_2-\alpha}-\frac{\gamma_1'}{\gamma_1-\alpha}\Big)ds=\frac{1}{2\pi i}\int_0^1\frac{\gamma'}{\gamma}\,ds=0.\quad∎
$$
:::

:::thm Theorem 10.40 (deformation theorem)
Let \(\gamma_1,\gamma_2\) be closed paths in \(\Omega\) with \(\gamma_1\sim\gamma_2\) (homotopic in \(\Omega\)). Then \(\operatorname{Ind}_{\gamma_1}=\operatorname{Ind}_{\gamma_2}\) on \(\Omega^c\).
:::

:::proof
Let \(H:[0,1]\times[0,1]\to\Omega\) be a homotopy between \(\gamma_1\) and \(\gamma_2\), and \(\alpha\in\Omega^c\). Since \(H([0,1]^2)\) is a compact subset of \(\Omega\), there is \(\varepsilon>0\) with

$$
|H(s,t)-\alpha|>2\varepsilon\qquad\forall s,t\in[0,1].
$$

\(H\) is uniformly continuous (\([0,1]^2\) compact), so there is \(n\) such that

$$
|s-s'|+|t-t'|\le\tfrac1n\;\Longrightarrow\;|H(s,t)-H(s',t')|<\tfrac{\varepsilon}{3}.
$$

For \(k=0,1,\dots,n\) let \(\delta_k\) be the closed polygon (path를 \(n\)개로 나누고 나눈 점을 line으로 잇는다)

$$
\delta_k(s)=H\Big(\frac in,\frac kn\Big)(ns+1-i)+H\Big(\frac{i-1}n,\frac kn\Big)(i-ns),\qquad\frac{i-1}{n}\le s\le\frac in,\ i=1,\dots,n .
$$

Then \(|\delta_k(s)-H(s,k/n)|<\varepsilon\), so \(|\delta_k(s)-\alpha|>2\varepsilon-\varepsilon=\varepsilon\). Also, comparing the vertices at levels \((k-1)/n\) and \(k/n\),

$$
|\delta_{k-1}(s)-\delta_k(s)|<\tfrac{\varepsilon}{3}<\varepsilon<|\delta_k(s)-\alpha| .
$$

By Lemma 10.39, \(\operatorname{Ind}_{\delta_{k-1}}(\alpha)=\operatorname{Ind}_{\delta_k}(\alpha)\) for \(k=1,\dots,n\), hence \(\operatorname{Ind}_{\delta_0}(\alpha)=\operatorname{Ind}_{\delta_n}(\alpha)\). Finally

$$
|\delta_0-\gamma_1|=|\delta_0-H(\cdot,0)|<\varepsilon<|\alpha-\gamma_1|,\qquad|\delta_n-\gamma_2|=|\delta_n-H(\cdot,1)|<\varepsilon<|\alpha-\gamma_2|,
$$

so again by 10.39, \(\operatorname{Ind}_{\delta_0}(\alpha)=\operatorname{Ind}_{\gamma_1}(\alpha)\) and \(\operatorname{Ind}_{\delta_n}(\alpha)=\operatorname{Ind}_{\gamma_2}(\alpha)\). Therefore \(\operatorname{Ind}_{\gamma_1}(\alpha)=\operatorname{Ind}_{\gamma_2}(\alpha)\). ∎
:::

:::fix 교정
노트는 \(\delta_{k-1}\)과 \(\delta_k\)를 비교하는 자리에서 \(|\frac in-\frac{i-1}n|+|\frac kn-\frac kn|=\frac1n\)로 적었다. 비교해야 하는 것은 \(t\) 방향의 두 층 \((k-1)/n,\ k/n\)이다.
:::
