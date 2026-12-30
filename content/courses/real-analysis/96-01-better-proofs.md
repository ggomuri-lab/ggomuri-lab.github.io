---
chapter: Review Notes
title: Better Proofs
---
:::ex Pointwise limits of operators: boundedness in one line
:::

:::proof Shorter proof
By Banach–Steinhaus \(M=\sup_n\|\Lambda_n\|<\infty\). Then \(\|\Lambda^*x\|=\lim_n\|\Lambda_nx\|\le M\|x\|\). No separate estimate for the first \(N\) terms is needed, since a convergent sequence is bounded. ∎
:::

:::ex The dual space is complete: a shorter route
:::

:::proof Shorter proof that \(X^*\) is complete
\(X^*=\mathcal L(X,\mathbb R)\). For a Cauchy sequence \((x_n^*)\) the restrictions to the closed unit ball \(B\) form a Cauchy sequence in the Banach space \(C_b(B)\) of bounded continuous functions with the sup norm. Its uniform limit is the restriction of a linear functional. ∎
:::

:::ex Lemma 6.2: the chain can be replaced by orthonormal vectors in Hilbert space
:::

:::proof Special case with a shorter proof
Let \(H\) be a Hilbert space and \(T\) compact and self-adjoint, with \(Te_n=\lambda_ne_n\), \(\|e_n\|=1\), \(\lambda_n\) distinct. Then the \(e_n\) are orthonormal, and

$$
\|Te_n-Te_m\|^2=\lambda_n^2+\lambda_m^2 .
$$

If \(\lambda_n\to\lambda\ne0\), the right side tends to \(2\lambda^2>0\), so \((Te_n)\) has no convergent subsequence. Hence \(\lambda=0\). ∎
:::

:::ex The Riemann–Lebesgue lemma by density
:::

:::proof Another proof
For \(f=\chi_{[a,b]}\),

$$
|\hat f(t)|=\frac{1}{\sqrt{2\pi}}\Big|\frac{e^{-iat}-e^{-ibt}}{it}\Big|\le\frac{2}{\sqrt{2\pi}\,|t|}\to0 .
$$

So \(\hat f(t)\to0\) for step functions. Step functions are dense in \(L^1\) and \(\|\hat f-\hat s\|_\infty\le\|f-s\|_1\), so \(\hat f(t)\to0\) for every \(f\in L^1\). ∎
:::

:::ex Theorem 6.13: from the polar decomposition
:::

:::proof 보충 풀이
By Theorem 6.12, \(d\lambda=h\,d|\lambda|\) with \(|h|=1\). So \(h\,d|\lambda|=g\,d\mu\), and therefore \(d|\lambda|=\bar h\,g\,d\mu\). Since \(|\lambda|\ge0\) and \(\mu\ge0\), \(\bar hg\ge0\) a.e., so \(\bar hg=|g|\). ∎
:::

:::ex The Hahn decomposition from the polar decomposition
:::

:::proof 보충 풀이
For a real measure \(\mu\) the function \(h\) in \(d\mu=h\,d|\mu|\) is real, so \(h=\pm1\). Let \(A=\{h=1\}\) and \(B=\{h=-1\}\). Then \(\mu^+=\tfrac12(1+h)\,d|\mu|=\chi_A\,d\mu\), and similarly \(\mu^-=-\chi_B\,d\mu\). ∎
:::
