:::def Nowhere dense, first category
\((\bar E)^{\circ}=\emptyset\), 즉 \(\bar E\)가 \(X\)의 nonempty open subset을 포함하지 않으면 \(E\subset X\)를 **nowhere dense**라 한다. \(X\)가 nowhere dense set들의 countable union이면 \(X\)는 **first category**이다.
:::

:::fix 교정
노트는 "no empty open subsets"라고 적었는데 nonempty open subset이다. first category의 정의도 "모든 countable union이 \(X\)"가 아니라 "\(X\)가 어떤 countable union으로 쓰인다"이다.
:::

:::thm 5.6 Baire's theorem
\(X\)가 complete metric space이면, \(X\)의 dense open subset의 모든 countable collection의 intersection은 \(X\)에서 dense이다. 동치로, 공집합이 아닌 complete metric space는 first category가 아니다.
:::

Baire 정리에서 uniform boundedness principle과 open mapping theorem이 나온다.

:::thm 5.8 Banach–Steinhaus
\(X\)를 Banach space, \(Y\)를 normed linear space, \(\{\Lambda_\alpha\}_{\alpha\in A}\)를 \(X\)에서 \(Y\)로의 bounded linear map들의 모임이라 하자. 그러면 다음 중 하나가 성립한다.

1. 모든 \(\alpha\in A\)에 대해 \(\|\Lambda_\alpha\|\le M\)인 \(M<\infty\)가 있다.
2. \(X\)의 어떤 dense \(G_\delta\) (open set의 countable intersection)의 모든 \(x\)에서 \(\sup_{\alpha\in A}\|\Lambda_\alpha x\|=\infty\)이다.

특히 모든 \(x\in X\)에서 \(\sup_\alpha\|\Lambda_\alpha x\|<\infty\)이면 \(\sup_\alpha\|\Lambda_\alpha\|<\infty\)이다.
:::

:::def 2.8 Semicontinuity
\(X\)를 topological space, \(f: X\to\mathbb R\)라 하자 (Rudin, p. 37). 모든 \(\alpha\in\mathbb R\)에 대해 \(\{x:f(x)>\alpha\}\)가 open이면 **lower semicontinuous**, \(\{x:f(x)<\alpha\}\)가 open이면 **upper semicontinuous**이다. \(f\)가 continuous일 필요충분조건은 둘 다인 것이다. lower semicontinuous function들의 supremum은 lower semicontinuous이고, upper semicontinuous function들의 infimum은 upper semicontinuous이다.
:::

:::proof 5.8: the sets \(V_n\)
\(\varphi(x)=\sup_{\alpha}\|\Lambda_\alpha x\|\), \(V_n=\{x\in X: \varphi(x)>n\}\) (\(n=1,2,3,\dots\))라 하자. 각 \(x\mapsto\|\Lambda_\alpha x\|\)는 continuous function의 합성이므로 continuous이고 따라서 lower semicontinuous이다. 그러므로 \(\varphi\)는 lower semicontinuous이고 각 \(V_n\)은 open이다. 두 가지 경우가 있다: 어떤 \(V_N\)이 dense가 아니거나, 모든 \(V_n\)이 dense이다.
:::

:::proof 5.8: some \(V_N\) is not dense
\(\|x\|\le r\)이면 \(x_0+x\notin V_N\)인 \(x_0\in X\), \(r>0\)가 있다. 즉

$$
\|\Lambda_\alpha(x_0+x)\|\le N\qquad(\alpha\in A,\ \|x\|\le r).
$$

\(x=(x_0+x)-x_0\)이므로

$$
\|\Lambda_\alpha x\|\le\|\Lambda_\alpha(x_0+x)\|+\|\Lambda_\alpha x_0\|\le2N .
$$

\(r\)로 나누고 supremum을 취하면 모든 \(\alpha\)에 대해 \(\|\Lambda_\alpha\|\le 2N/r=:M\)이다.
:::

:::proof 5.8: every \(V_n\) is dense
Baire 정리에 의해 \(\bigcap_nV_n\)은 \(X\)의 dense \(G_\delta\)이다. \(x\in\bigcap_nV_n\)이면 모든 \(n\)에 대해 \(\varphi(x)>n\)이므로 \(\sup_\alpha\|\Lambda_\alpha x\|=\infty\)이다. ∎
:::

:::note
\(\Lambda_\alpha\)가 linear가 아니면 pointwise bounded이면서 uniformly bounded가 아닐 수 있다.
:::
