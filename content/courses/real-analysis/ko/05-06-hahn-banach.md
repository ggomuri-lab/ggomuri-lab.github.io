:::thm 5.16 Hahn–Banach
\(M\)이 normed linear space \(X\)의 subspace이고 \(f\)가 \(M\) 위의 bounded linear functional이면, \(f\)는 \(\|F\|=\|f\|\)인 \(X\) 위의 bounded linear functional \(F\)로 확장된다.
:::

:::note Motivation: the projection theorem (4.11)
\(M\)을 Hilbert space \(H\)의 closed subspace라 하자. 모든 \(x\in H\)는 \(x=Px+Qx\), \(Px\in M\), \(Qx\in M^{\perp}\)로 유일하게 분해된다. 이들은 \(M\)과 \(M^\perp\)에서 \(x\)에 가장 가까운 점이고, \(P\)와 \(Q\)는 linear이며, \(\|x\|^2=\|Px\|^2+\|Qx\|^2\)이다.

inner product가 없는 normed space에서도 이런 일을 할 수 있을까? \(H\)에서 \(v\mapsto(w,v)\)는 linear map이고 \((w,v)=0\)은 \(w\perp v\)를 뜻한다. 그러므로 normed space에서는 linear functional \(f\)가 \(w\)의 역할을 할 수 있다: \(f(v)=0\)을 "\(f\perp v\)"로 읽는다. Hahn–Banach 정리는 그런 functional이 충분히 많음을 보장한다.
:::

:::fix 교정
노트는 "projection theorem이 normed space로 확장되는가? Yes"라고 적었다. 일반 normed space에서는 가장 가까운 점이 없거나 여러 개일 수 있다. Hahn–Banach가 옮겨 주는 것은 projection 자체가 아니라 orthogonality를 대신할 functional이다(5.8의 minimum norm 문제 참조).
:::

:::proof Real case: one more dimension
\(X\)를 real normed space라 하자. \(\|f\|=0\)이면 \(F=0\)으로 하고, 아니면 \(\|f\|=1\)이라 해도 된다. \(x_0\notin M\)을 택하고 \(M_1=\operatorname{span}\{M,x_0\}\), 즉 \(x+\lambda x_0\) (\(x\in M\))들의 집합이라 하자. 임의의 real \(\alpha\)에 대해

$$
f_1(x+\lambda x_0)=f(x)+\lambda\alpha
$$

는 잘 정의된 \(f\)의 linear extension이다. \(\|f_1\|=1\), 즉 다음을 원한다.

$$
|f(x)+\lambda\alpha|\le\|x+\lambda x_0\|\qquad(x\in M,\ \lambda\in\mathbb R).
$$

\(\lambda\ne0\)일 때 \(x\)를 \(-\lambda x\)로 바꾸면 이는 \(|f(x)-\alpha|\le\|x-x_0\|\), 즉 \(A_x\le\alpha\le B_x\)가 된다. 여기서

$$
A_x=f(x)-\|x-x_0\|,\qquad B_x=f(x)+\|x-x_0\| .
$$

이런 \(\alpha\)가 있을 필요충분조건은 모든 \(x,y\in M\)에서 \(A_x\le B_y\)인 것이다. 실제로

$$
f(x)-f(y)=f(x-y)\le\|x-y\|\le\|x-x_0\|+\|y-x_0\| .
$$

따라서 \(\|f_1\|\le1\)이다. \(f_1\)은 \(f\)의 확장이므로 \(\|f_1\|\ge\|f\|=1\). 그러므로 \(\|f_1\|=1\).
:::

:::proof 보충 풀이: from one dimension to all of X
\(M'\supset M\)이 subspace이고 \(f'\)가 \(\|f'\|=1\)인 \(f\)의 \(M'\)로의 linear extension인 쌍 \((M',f')\)의 집합을 \(\mathcal P\)라 하고 extension으로 순서를 준다. chain의 합집합은 다시 \(\mathcal P\)에 속하므로 Zorn's lemma에 의해 maximal element \((M',F)\)가 있다. \(M'\ne X\)이면 위의 단계로 \(F\)를 더 확장할 수 있어 maximality에 모순이다. 따라서 \(M'=X\).
:::

:::proof 보충 풀이: complex case
\(X\)가 complex이고 \(u=\operatorname{Re}f\)라 하자. 그러면 \(u\)는 real linear이고 \(f(x)=u(x)-iu(ix)\), \(\|u\|=\|f\|\)이다. \(u\)를 같은 norm의 \(X\) 위의 real linear \(U\)로 확장하고 \(F(x)=U(x)-iU(ix)\)로 둔다. \(F\)는 complex linear이고 \(f\)의 확장이다. \(x\)에 대해 \(\theta F(x)=|F(x)|\)인 \(|\theta|=1\)을 택하면 \(|F(x)|=F(\theta x)=U(\theta x)\le\|f\|\,\|x\|\)이다. ∎
:::

:::fix 교정
노트는 한 차원을 늘리는 단계에서 "항상 확장 가능"으로 끝냈다. 차원이 무한하면 Zorn's lemma(Rudin은 Hausdorff maximality theorem)가 필요하고, 복소 공간은 real part를 써서 따로 다뤄야 한다. 또 \(B_y\)는 \(f(y)+\|y-x_0\|\)이다(노트에는 부호가 \(-\)).
:::
