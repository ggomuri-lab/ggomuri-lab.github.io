:::def 7.6 Lebesgue point
\(f\in L^1(\mathbb R^k)\)라 하자. 다음이 성립하는 점 \(x\in\mathbb R^k\)를 \(f\)의 **Lebesgue point**라 한다.

$$
\lim_{r\to0}\frac{1}{m(B_r)}\int_{B(x,r)}|f(y)-f(x)|\,dm(y)=0\qquad(*)
$$

즉 \(x\)를 중심으로 하는 작은 ball에서 \(|f-f(x)|\)의 평균이 작다. \(f\)가 \(x\)에서 continuous이면 \((*)\)가 성립하므로 모든 연속점은 Lebesgue point이다.
:::

:::thm 7.7
\(f\in L^1(\mathbb R^k)\)이면 거의 모든 \(x\in\mathbb R^k\)가 \(f\)의 Lebesgue point이다.
:::

:::thm 7.8
\(\mu\)를 \(\mu\ll m\)인 \(\mathbb R^k\) 위의 complex Borel measure, \(f=d\mu/dm\)이라 하자. 그러면 a.e. \([m]\)로 \(D\mu=f\)이고, 모든 Borel set \(E\)에 대해

$$
\mu(E)=\int_E(D\mu)\,dm
$$
:::

:::proof 보충 풀이
\(f\)의 Lebesgue point \(x\)에서

$$
\Big|\frac{\mu(B(x,r))}{m(B_r)}-f(x)\Big|\le\frac{1}{m(B_r)}\int_{B(x,r)}|f-f(x)|\,dm\to0 .
$$

Theorem 7.7에 의해 a.e.에서 그렇다. 둘째 식은 Radon–Nikodym 정리이다. ∎
:::

거칠게 말해 symmetric derivative \(D\mu\)가 Radon–Nikodym derivative이다: \(d\mu/dm\)은 quotient \(Q_r\mu\)의 극한으로도 얻어진다.

:::def 7.9 Shrinking nicely
\(x\in\mathbb R^k\)라 하자. Borel set \(\{E_i\}\)에 대해 \(\alpha>0\)와 \(r_i\downarrow0\)인 ball \(B(x,r_i)\)가 있어 다음이 성립하면 \(\{E_i\}\)는 **\(x\)로 nicely shrink**한다고 한다.

$$
E_i\subset B(x,r_i),\qquad m(E_i)\ge\alpha\,m(B(x,r_i))\qquad(i=1,2,3,\dots).
$$
:::

:::ex
\(m(E_i)=1/i^2\), \(m(B(x,r_i))=1/i\)이면 \(m(E_i)/m(B(x,r_i))=1/i\to0\)이므로 \(E_i\)는 \(x\)로 nicely shrink하지 않는다.
:::

:::thm 7.10
각 \(x\in\mathbb R^k\)에 대해 \(\{E_i(x)\}\)가 \(x\)로 nicely shrink하고 \(f\in L^1(\mathbb R^k)\)라 하자. 그러면 \(f\)의 모든 Lebesgue point에서, 따라서 a.e. \([m]\)로

$$
f(x)=\lim_{i\to\infty}\frac{1}{m(E_i(x))}\int_{E_i(x)}f\,dm
$$
:::

:::proof
\(x\)를 Lebesgue point, \(\alpha(x),r_i\)를 7.9의 것이라 하자. \(\alpha(x)\,m(B(x,r_i))\le m(E_i(x))\)이고 \(E_i(x)\subset B(x,r_i)\)이므로

$$
\frac{\alpha(x)}{m(E_i(x))}\int_{E_i(x)}|f-f(x)|\,dm\le\frac{1}{m(B(x,r_i))}\int_{B(x,r_i)}|f-f(x)|\,dm\to0 .
$$

\(\alpha(x)>0\)이므로 \(E_i(x)\) 위의 \(f\)의 평균은 \(f(x)\)로 간다. ∎
:::
