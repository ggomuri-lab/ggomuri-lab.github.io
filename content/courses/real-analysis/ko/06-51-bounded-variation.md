:::thm Lemma 6.3
\(z_1,\dots,z_N\in\mathbb C\)이면 다음을 만족하는 \(S\subset\{1,2,\dots,N\}\)가 있다.

$$
\Big|\sum_{k\in S}z_k\Big|\ge\frac1\pi\sum_{k=1}^{N}|z_k|.
$$
:::

:::proof
\(z_k=|z_k|e^{i\alpha_k}\)로 쓰고 \(-\pi\le\theta\le\pi\)에 대해 \(S(\theta)=\{k: \cos(\alpha_k-\theta)>0\}\)라 하자. 그러면

$$
\Big|\sum_{S(\theta)}z_k\Big|=\Big|\sum_{S(\theta)}e^{-i\theta}z_k\Big|\ge\operatorname{Re}\sum_{S(\theta)}e^{-i\theta}z_k=\sum_{k=1}^{N}|z_k|\cos^+(\alpha_k-\theta).
$$

마지막 합이 최대가 되는 \(\theta_0\)를 택하고 \(S=S(\theta_0)\)로 둔다. 모든 \(\alpha\)에 대해 \(\int_{-\pi}^{\pi}\cos^+(\alpha-\theta)\,d\theta=2\)이므로, \(\theta\)에 대해 적분하면

$$
2\pi\Big|\sum_{S}z_k\Big|\ge\sum_{k=1}^{N}|z_k|\int_{-\pi}^{\pi}\cos^+(\alpha_k-\theta)\,d\theta=2\sum_{k=1}^{N}|z_k|.\quad∎
$$
:::

:::thm 6.4
\(\mu\)가 \(X\) 위의 complex measure이면 \(|\mu|(X)<\infty\)이다.
:::

:::proof Splitting a set of infinite variation
어떤 \(E\in\mathfrak M\)에서 \(|\mu|(E)=\infty\)라 하자. \(t=\pi(1+|\mu(E)|)\)로 둔다. \(|\mu|(E)>t\)이므로 \(\sum_{i=1}^{N}|\mu(E_i)|>t\)인 \(E\)의 partition \(\{E_i\}\)와 \(N\)이 있다. \(z_i=\mu(E_i)\)에 Lemma 6.3을 적용하면 \(E_i\)들 일부의 합집합 \(A\)가 있어

$$
|\mu(A)|>\frac t\pi\ge1.
$$

\(B=E\setminus A\)라 하면

$$
|\mu(B)|=|\mu(E)-\mu(A)|\ge|\mu(A)|-|\mu(E)|>\frac t\pi-|\mu(E)|=1.
$$

즉 \(E\)는 \(|\mu(A)|>1\), \(|\mu(B)|>1\)인 disjoint한 \(A,B\)로 나뉜다. \(|\mu|\)가 measure이므로 \(|\mu|(A)\), \(|\mu|(B)\) 중 적어도 하나는 무한대이다.
:::

:::proof Conclusion
\(|\mu|(X)=\infty\)이면 \(|\mu(A_1)|>1\), \(|\mu|(B_1)=\infty\)인 disjoint한 \(A_1,B_1\)이 있다. \(B_1\)을 나누면 \(|\mu(A_2)|>1\), \(|\mu|(B_2)=\infty\)인 \(A_2,B_2\subset B_1\)을 얻는다. 계속하면 \(|\mu(A_i)|>1\)인 disjoint set \(A_i\)들을 얻는다. 그러면

$$
\mu\Big(\bigcup_iA_i\Big)=\sum_i\mu(A_i),
$$

인데 \(\mu(A_i)\)가 \(0\)으로 가지 않으므로 급수가 수렴할 수 없어 모순이다. ∎
:::

:::def Remark 6.5: the space of complex measures
\(\mathfrak M\) 위의 complex measure \(\mu,\lambda\)와 scalar \(c\)에 대해 다음과 같이 정의한다.

$$
(\mu+\lambda)(E)=\mu(E)+\lambda(E),\qquad(c\mu)(E)=c\,\mu(E).
$$

이들은 complex measure이므로 \(\mathfrak M\) 위의 complex measure 전체는 vector space이다. \(\|\mu\|=|\mu|(X)<\infty\)로 두면 normed linear space가 된다.
:::
