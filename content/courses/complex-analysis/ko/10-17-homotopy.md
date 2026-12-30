:::note 보충: homotopy의 정의
\(\Omega\) 안의 두 closed path \(\gamma_1,\gamma_2:[0,1]\to\Omega\)가 **homotopic** (\(\gamma_1\sim\gamma_2\))이라는 것은 continuous function \(H:[0,1]\times[0,1]\to\Omega\)가 있어서

$$
H(s,0)=\gamma_1(s),\qquad H(s,1)=\gamma_2(s),\qquad H(0,t)=H(1,t)
$$

를 만족한다는 뜻이다. (필기에는 정의가 따로 없고 아래 증명에서 이 세 조건을 쓴다.)
:::

:::thm Lemma 10.39
\(\gamma_1,\gamma_2\)를 (\([0,1]\) 위의) closed path, \(\alpha\in\mathbb C\)라 하자. 다음이 성립하면

$$
|\gamma_2(s)-\gamma_1(s)|<|\alpha-\gamma_1(s)|\qquad\forall s\in[0,1],
$$

\(\operatorname{Ind}_{\gamma_1}(\alpha)=\operatorname{Ind}_{\gamma_2}(\alpha)\)이다.
:::

:::note 그림으로 보면
\(\alpha\)는 나무, \(\gamma_1\)은 사람, \(\gamma_2\)는 강아지다. 사람과 나무 사이의 distance가 사람과 강아지 사이의 distance보다 (strictly) 크면, 사람이 한 바퀴 돌 때 강아지도 나무에 부딪히거나 꼬이지 않고 같은 횟수를 돈다.
:::

:::proof
\(\gamma=\dfrac{\gamma_2-\alpha}{\gamma_1-\alpha}\)라 하자. 그러면

$$
\frac{\gamma'}{\gamma}=\frac{\gamma_2'(\gamma_1-\alpha)-\gamma_1'(\gamma_2-\alpha)}{(\gamma_1-\alpha)(\gamma_2-\alpha)}=\frac{\gamma_2'}{\gamma_2-\alpha}-\frac{\gamma_1'}{\gamma_1-\alpha},
$$

그리고

$$
|\gamma-1|=\Big|\frac{\gamma_2-\gamma_1}{\gamma_1-\alpha}\Big|<\frac{|\gamma_1-\alpha|}{|\gamma_1-\alpha|}=1 .
$$

따라서 \(\gamma^*\subset D(1;1)\)이고 거기서 \(1/z\)은 holomorphic이다. Cauchy's theorem에 의해

$$
2\pi i\,\operatorname{Ind}_\gamma(0)=\int_\gamma\frac{dz}{z}=\int_0^1\frac{\gamma'}{\gamma}\,ds=0 .
$$

그러므로

$$
\operatorname{Ind}_{\gamma_2}(\alpha)-\operatorname{Ind}_{\gamma_1}(\alpha)=\frac{1}{2\pi i}\int_0^1\Big(\frac{\gamma_2'}{\gamma_2-\alpha}-\frac{\gamma_1'}{\gamma_1-\alpha}\Big)ds=\frac{1}{2\pi i}\int_0^1\frac{\gamma'}{\gamma}\,ds=0.\quad∎
$$
:::

:::thm Theorem 10.40 (deformation theorem)
\(\gamma_1,\gamma_2\)가 \(\Omega\) 안의 closed path이고 \(\gamma_1\sim\gamma_2\) (\(\Omega\)에서 homotopic)라 하자. 그러면 \(\Omega^c\)에서 \(\operatorname{Ind}_{\gamma_1}=\operatorname{Ind}_{\gamma_2}\)이다.
:::

:::proof
\(H:[0,1]\times[0,1]\to\Omega\)를 \(\gamma_1\)과 \(\gamma_2\) 사이의 homotopy, \(\alpha\in\Omega^c\)라 하자. \(H([0,1]^2)\)는 \(\Omega\)의 compact subset이므로 다음을 만족하는 \(\varepsilon>0\)이 있다.

$$
|H(s,t)-\alpha|>2\varepsilon\qquad\forall s,t\in[0,1].
$$

\(H\)는 uniformly continuous (\([0,1]^2\) compact)이므로 다음을 만족하는 \(n\)이 있다.

$$
|s-s'|+|t-t'|\le\tfrac1n\;\Longrightarrow\;|H(s,t)-H(s',t')|<\tfrac{\varepsilon}{3}.
$$

\(k=0,1,\dots,n\)에 대해 \(\delta_k\)를 다음 closed polygon이라 하자 (path를 \(n\)개로 나누고 나눈 점을 line으로 잇는다).

$$
\delta_k(s)=H\Big(\frac in,\frac kn\Big)(ns+1-i)+H\Big(\frac{i-1}n,\frac kn\Big)(i-ns),\qquad\frac{i-1}{n}\le s\le\frac in,\ i=1,\dots,n .
$$

그러면 \(|\delta_k(s)-H(s,k/n)|<\varepsilon\)이므로 \(|\delta_k(s)-\alpha|>2\varepsilon-\varepsilon=\varepsilon\)이다. 또한 \((k-1)/n\)층과 \(k/n\)층의 vertex를 비교하면

$$
|\delta_{k-1}(s)-\delta_k(s)|<\tfrac{\varepsilon}{3}<\varepsilon<|\delta_k(s)-\alpha| .
$$

Lemma 10.39에 의해 \(k=1,\dots,n\)에서 \(\operatorname{Ind}_{\delta_{k-1}}(\alpha)=\operatorname{Ind}_{\delta_k}(\alpha)\)이므로 \(\operatorname{Ind}_{\delta_0}(\alpha)=\operatorname{Ind}_{\delta_n}(\alpha)\)이다. 마지막으로

$$
|\delta_0-\gamma_1|=|\delta_0-H(\cdot,0)|<\varepsilon<|\alpha-\gamma_1|,\qquad|\delta_n-\gamma_2|=|\delta_n-H(\cdot,1)|<\varepsilon<|\alpha-\gamma_2|,
$$

이므로 다시 10.39에 의해 \(\operatorname{Ind}_{\delta_0}(\alpha)=\operatorname{Ind}_{\gamma_1}(\alpha)\), \(\operatorname{Ind}_{\delta_n}(\alpha)=\operatorname{Ind}_{\gamma_2}(\alpha)\)이다. 따라서 \(\operatorname{Ind}_{\gamma_1}(\alpha)=\operatorname{Ind}_{\gamma_2}(\alpha)\)이다. ∎
:::

:::fix 교정
노트는 \(\delta_{k-1}\)과 \(\delta_k\)를 비교하는 자리에서 \(|\frac in-\frac{i-1}n|+|\frac kn-\frac kn|=\frac1n\)로 적었다. 비교해야 하는 것은 \(t\) 방향의 두 층 \((k-1)/n,\ k/n\)이다.
:::
