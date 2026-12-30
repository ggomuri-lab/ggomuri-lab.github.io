:::ex operator의 pointwise limit: 한 줄로 보이는 boundedness
:::

:::proof Shorter proof
Banach–Steinhaus에 의해 \(M=\sup_n\|\Lambda_n\|<\infty\)이다. 그러면 \(\|\Lambda^*x\|=\lim_n\|\Lambda_nx\|\le M\|x\|\)이다. 수렴하는 수열은 bounded이므로 처음 \(N\)개 항을 따로 평가할 필요가 없다. ∎
:::

:::ex dual space의 completeness: 더 짧은 길
:::

:::proof Shorter proof that \(X^*\) is complete
\(X^*=\mathcal L(X,\mathbb R)\)이다. Cauchy sequence \((x_n^*)\)를 closed unit ball \(B\)에 제한하면 sup norm의 bounded continuous function Banach space \(C_b(B)\)의 Cauchy sequence가 된다. 그 uniform limit은 어떤 linear functional의 제한이다. ∎
:::

:::ex Lemma 6.2: Hilbert space에서는 chain 대신 orthonormal vector
:::

:::proof Special case with a shorter proof
\(H\)를 Hilbert space, \(T\)를 compact self-adjoint, \(Te_n=\lambda_ne_n\), \(\|e_n\|=1\), \(\lambda_n\)은 서로 다르다고 하자. 그러면 \(e_n\)은 orthonormal이고

$$
\|Te_n-Te_m\|^2=\lambda_n^2+\lambda_m^2 .
$$

\(\lambda_n\to\lambda\ne0\)이면 우변은 \(2\lambda^2>0\)으로 가므로 \((Te_n)\)은 convergent subsequence가 없다. 따라서 \(\lambda=0\). ∎
:::

:::ex density로 보이는 Riemann–Lebesgue lemma
:::

:::proof Another proof
\(f=\chi_{[a,b]}\)이면

$$
|\hat f(t)|=\frac{1}{\sqrt{2\pi}}\Big|\frac{e^{-iat}-e^{-ibt}}{it}\Big|\le\frac{2}{\sqrt{2\pi}\,|t|}\to0 .
$$

따라서 step function에서 \(\hat f(t)\to0\)이다. step function은 \(L^1\)에서 dense이고 \(\|\hat f-\hat s\|_\infty\le\|f-s\|_1\)이므로 모든 \(f\in L^1\)에서 \(\hat f(t)\to0\)이다. ∎
:::

:::ex Theorem 6.13: polar decomposition에서
:::

:::proof 보충 풀이
Theorem 6.12에 의해 \(|h|=1\)인 \(d\lambda=h\,d|\lambda|\)이다. 따라서 \(h\,d|\lambda|=g\,d\mu\)이고 \(d|\lambda|=\bar h\,g\,d\mu\)이다. \(|\lambda|\ge0\), \(\mu\ge0\)이므로 a.e. \(\bar hg\ge0\), 따라서 \(\bar hg=|g|\)이다. ∎
:::

:::ex polar decomposition에서 얻는 Hahn decomposition
:::

:::proof 보충 풀이
real measure \(\mu\)에서 \(d\mu=h\,d|\mu|\)의 \(h\)는 real이므로 \(h=\pm1\)이다. \(A=\{h=1\}\), \(B=\{h=-1\}\)라 하자. 그러면 \(\mu^+=\tfrac12(1+h)\,d|\mu|=\chi_A\,d\mu\)이고, 마찬가지로 \(\mu^-=-\chi_B\,d\mu\)이다. ∎
:::
